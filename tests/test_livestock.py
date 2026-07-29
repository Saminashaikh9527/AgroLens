from member3_livestock_ai.src.counting import count_animals


def test_count_animals():
    assert count_animals(["cow", "sheep"]) == 2
