import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import client


VALID_DRAFT_ID = "task_7Qm2Xc9LpR4vT8sKa1Nf6YbH3eWdJ0uZ"


class TestBeatApiKling45Client(unittest.TestCase):
    def test_defaults(self):
        self.assertEqual(client.ENDPOINT, "/v1/videos/tasks")
        self.assertEqual(client.DEFAULT_MODEL, "kling-v4.5-preview")

    def test_headers_include_idempotency(self):
        h = client._headers("sk-test", idempotency=True)
        self.assertEqual(h["Authorization"], "Bearer sk-test")
        self.assertIn("Idempotency-Key", h)

    def test_missing_key_raises(self):
        with self.assertRaises(RuntimeError):
            client.create_task({"model": client.DEFAULT_MODEL, "prompt": "hi"}, api_key="")

    def test_valid_1080p_and_draft_payloads(self):
        client.validate_kling_45_payload(
            {
                "model": "kling-v4.5-preview",
                "prompt": "Ocean cliff at dusk",
                "duration": 45,
                "aspect_ratio": "21:9",
                "resolution": "1080p",
                "generate_audio": True,
                "images": ["https://cdn.beatapi.io/samples/smart-bottle.png"],
            }
        )
        client.validate_kling_45_payload(
            {
                "model": "kling-v4.5-preview",
                "prompt": "Draft pass",
                "duration": 8,
                "draft": True,
                "resolution": "480p",
            }
        )
        client.validate_kling_45_payload(
            {
                "model": "kling-v4.5-preview",
                "draft_task_id": VALID_DRAFT_ID,
                "resolution": "1080p",
            }
        )

    def test_rejects_invalid_kling_45_combinations(self):
        # 480p without draft: true
        with self.assertRaises(ValueError):
            client.validate_kling_45_payload(
                {"model": "kling-v4.5-preview", "prompt": "hi", "resolution": "480p"}
            )
        # draft + draft_task_id conflict
        with self.assertRaises(ValueError):
            client.validate_kling_45_payload(
                {"model": "kling-v4.5-preview", "draft": True, "draft_task_id": VALID_DRAFT_ID}
            )
        # prompt sent alongside draft_task_id
        with self.assertRaises(ValueError):
            client.validate_kling_45_payload(
                {"model": "kling-v4.5-preview", "draft_task_id": VALID_DRAFT_ID, "prompt": "override"}
            )
        # duration out of 4..45 bounds
        with self.assertRaises(ValueError):
            client.validate_kling_45_payload(
                {"model": "kling-v4.5-preview", "prompt": "hi", "duration": 3}
            )
        with self.assertRaises(ValueError):
            client.validate_kling_45_payload(
                {"model": "kling-v4.5-preview", "prompt": "hi", "duration": 46}
            )
        # more than 2 frames
        with self.assertRaises(ValueError):
            client.validate_kling_45_payload(
                {
                    "model": "kling-v4.5-preview",
                    "prompt": "hi",
                    "images": ["https://a.example/1.png", "https://a.example/2.png", "https://a.example/3.png"],
                }
            )


if __name__ == "__main__":
    unittest.main()
