import unittest
from types import SimpleNamespace

from image_generator import _image_result


class ImageGeneratorTests(unittest.TestCase):
    def test_image_result_returns_url(self):
        response = SimpleNamespace(data=[SimpleNamespace(url="https://example.com/image.png", b64_json=None)])
        self.assertEqual(_image_result(response), "https://example.com/image.png")

    def test_image_result_returns_data_uri(self):
        response = SimpleNamespace(data=[SimpleNamespace(url=None, b64_json="encoded-image")])
        self.assertEqual(_image_result(response), "data:image/png;base64,encoded-image")

    def test_image_result_rejects_empty_response(self):
        response = SimpleNamespace(data=[])
        with self.assertRaises(RuntimeError):
            _image_result(response)


if __name__ == "__main__":
    unittest.main()