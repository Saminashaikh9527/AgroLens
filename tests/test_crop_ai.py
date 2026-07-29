from member1_crop_ai.src.preprocessing import preprocess_data


def test_preprocess_data():
    assert preprocess_data([1, 2, 3]) == [1, 2, 3]
