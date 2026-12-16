/**
 * Zero-dependency strictly typed TypeScript client for Kling 4.5 Preview via BeatAPI.
 * Works in Node.js 20+, Deno, Bun, Next.js Route Handlers, and Cloudflare Workers.
 */

export type Kling45AspectRatio = '16:9' | '9:16' | '1:1' | '4:3' | '3:4' | '21:9';
export type Kling45Resolution = '480p' | '1080p';
export type KlingModelId = 'kling-v4.5-preview' | 'kling-v4' | 'kling-v4-flash' | (string & {});

export interface CreateKling45Request {
  model?: KlingModelId;
  /** Required unless draft_task_id is provided (1–5000 chars). */
  prompt?: string;
  /** Output resolution: '1080p' for finals, '480p' only when draft: true. */
  resolution?: Kling45Resolution | '720p';
  /** Aspect ratio (16:9, 9:16, 1:1, 4:3, 3:4, 21:9). Defaults to '16:9'. */
  aspect_ratio?: Kling45AspectRatio;
  /** Whole seconds: 4–45 for kling-v4.5-preview (default 5). */
  duration?: number;
  /** 1 HTTPS URL for first frame, or 2 HTTPS URLs for [first_frame, last_frame]. */
  images?: string[];
  /** Generate a cheaper 480p draft ($0.049/sec) that can be promoted to 1080p within 7 days. */
  draft?: boolean;
  /** Finished 480p draft task ID (task_<32 alnum>) to render as a 1080p final ($0.1576/sec). */
  draft_task_id?: string;
  /** Generate synced stereo audio (default true; does not change price). */
  generate_audio?: boolean;
  /** Optional public HTTPS URL for signed webhook notifications (<= 2048 chars). */
  callback_url?: string;
  /** Legacy Kling v4 / v4-flash multimodal reference inputs. */
  reference_images?: string[];
  reference_videos?: string[];
  reference_audios?: string[];
}

export interface BeatApiTaskMedia {
  type: 'video' | 'image' | 'audio';
  url: string;
  mime_type: string;
}

export interface BeatApiTaskUsage {
  credits_reserved?: number;
  credits_settled?: number;
  credits_refunded?: number;
  credits_charged?: number;
  billable_duration_seconds?: number;
}

export interface BeatApiTask {
  id: string;
  object?: string;
  task_kind?: string;
  model?: string;
  status: 'queued' | 'processing' | 'running' | 'succeeded' | 'failed' | 'canceled';
  stage?: string;
  poll_after_seconds?: number;
  output?: { url?: string; media?: BeatApiTaskMedia[] } | null;
  usage?: BeatApiTaskUsage;
  request_id?: string;
  error_code?: string | null;
  error_message?: string | null;
  retryable?: boolean;
  error?: { code?: string; message?: string; retryable?: boolean } | null;
}

export class BeatApiError extends Error {
  constructor(
    message: string,
    public readonly status: number,
    public readonly code?: string,
    public readonly retryable?: boolean,
  ) {
    super(message);
    this.name = 'BeatApiError';
  }
}

const DRAFT_TASK_ID_RE = /^task_[0-9A-Za-z]{32}$/;

export class BeatApiKling45Client {
  private readonly apiKey: string;
  private readonly baseUrl: string;
  private readonly defaultModel: string;

  constructor(options: { apiKey?: string; baseUrl?: string; defaultModel?: string } = {}) {
    this.apiKey = (options.apiKey ?? process.env.BEATAPI_API_KEY ?? '').trim();
    this.baseUrl = (options.baseUrl ?? process.env.BEATAPI_BASE_URL ?? 'https://api.beatapi.io').replace(/\/+$/, '');
    this.defaultModel = (options.defaultModel ?? process.env.BEATAPI_MODEL ?? 'kling-v4.5-preview').trim();
    if (!this.apiKey) {
      throw new BeatApiError('Set BEATAPI_API_KEY from https://beatapi.io/dashboard/apikeys', 401, 'missing_api_key');
    }
  }

  async createTask(req: CreateKling45Request, idempotencyKey: string = crypto.randomUUID()): Promise<BeatApiTask> {
    const payload: CreateKling45Request = { model: this.defaultModel, ...req };
    if (payload.model === 'kling-v4.5-preview') {
      this.validateKling45Request(payload);
    }

    const res = await fetch(`${this.baseUrl}/v1/videos/tasks`, {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${this.apiKey}`,
        'Content-Type': 'application/json',
        'Idempotency-Key': idempotencyKey,
      },
      body: JSON.stringify(payload),
    });
    const body = (await res.json().catch(() => ({}))) as {
      data?: BeatApiTask;
      error?: { code?: string; message?: string; retryable?: boolean };
    };
    if (!res.ok || !body.data) {
      throw new BeatApiError(
        body.error?.message ?? `BeatAPI HTTP ${res.status}`,
        res.status,
        body.error?.code,
        body.error?.retryable,
      );
    }
    return body.data;
  }

  async createDraft(
    req: Omit<CreateKling45Request, 'model' | 'draft' | 'draft_task_id' | 'resolution'> & { prompt: string },
    idempotencyKey?: string,
  ): Promise<BeatApiTask> {
    return this.createTask(
      {
        ...req,
        model: 'kling-v4.5-preview',
        draft: true,
        resolution: '480p',
      },
      idempotencyKey,
    );
  }

  async finalizeDraft(draftTaskId: string, options: { callback_url?: string } = {}, idempotencyKey?: string): Promise<BeatApiTask> {
    return this.createTask(
      {
        model: 'kling-v4.5-preview',
        draft_task_id: draftTaskId,
        resolution: '1080p',
        ...(options.callback_url ? { callback_url: options.callback_url } : {}),
      },
      idempotencyKey,
    );
  }

  async getTask(taskId: string): Promise<BeatApiTask> {
    const res = await fetch(`${this.baseUrl}/v1/tasks/${encodeURIComponent(taskId)}`, {
      headers: { Authorization: `Bearer ${this.apiKey}` },
    });
    const body = (await res.json().catch(() => ({}))) as {
      data?: BeatApiTask;
      error?: { code?: string; message?: string; retryable?: boolean };
    };
    if (!res.ok || !body.data) {
      throw new BeatApiError(
        body.error?.message ?? `BeatAPI HTTP ${res.status}`,
        res.status,
        body.error?.code,
        body.error?.retryable,
      );
    }
    return body.data;
  }

  async waitForTask(taskId: string, timeoutMs = 900_000): Promise<BeatApiTask> {
    const deadline = Date.now() + timeoutMs;
    while (true) {
      const task = await this.getTask(taskId);
      if (task.status === 'succeeded' || task.status === 'failed' || task.status === 'canceled') {
        return task;
      }
      if (Date.now() >= deadline) {
        throw new BeatApiError(`Task ${taskId} timed out in state ${task.status}`, 408, 'poll_timeout');
      }
      await new Promise((r) => setTimeout(r, Math.max(4, Number(task.poll_after_seconds) || 8) * 1000));
    }
  }

  private validateKling45Request(req: CreateKling45Request): void {
    if (req.draft && req.draft_task_id) {
      throw new BeatApiError('Send either draft or draft_task_id, not both.', 400, 'bad_request');
    }
    if (req.draft_task_id) {
      if (!DRAFT_TASK_ID_RE.test(req.draft_task_id)) {
        throw new BeatApiError(
          '"draft_task_id" must be "task_" followed by 32 letters or digits.',
          400,
          'bad_request',
        );
      }
      if (req.prompt || req.images || req.duration !== undefined || req.aspect_ratio || req.generate_audio !== undefined) {
        throw new BeatApiError(
          'Only resolution ("1080p") and callback_url may be sent alongside draft_task_id.',
          400,
          'bad_request',
        );
      }
      if (req.resolution && req.resolution !== '1080p') {
        throw new BeatApiError('A final video from draft_task_id is 1080p only.', 400, 'bad_request');
      }
      return;
    }
    if (!req.prompt || req.prompt.length > 5000) {
      throw new BeatApiError('"prompt" is required (1–5000 characters) unless draft_task_id is sent.', 400, 'bad_request');
    }
    if (req.draft && req.resolution && req.resolution !== '480p') {
      throw new BeatApiError('A draft is 480p only; omit resolution or send "480p".', 400, 'bad_request');
    }
    if (!req.draft && req.resolution === '480p') {
      throw new BeatApiError('480p is only for drafts: send draft: true.', 400, 'bad_request');
    }
    if (req.duration !== undefined && (!Number.isInteger(req.duration) || req.duration < 4 || req.duration > 45)) {
      throw new BeatApiError('"duration" must be a whole number between 4 and 45 seconds.', 400, 'bad_request');
    }
    if (req.images && (req.images.length < 1 || req.images.length > 2)) {
      throw new BeatApiError('"images" accepts 1 (first frame) or 2 (first and last frame) HTTPS URLs.', 400, 'bad_request');
    }
  }
}
