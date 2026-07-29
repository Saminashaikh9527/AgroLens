from member2_agrolens_lens.src.image_upload import upload_image


def test_upload_image():
    assert upload_image("demo.png")["status"] == "uploaded"
