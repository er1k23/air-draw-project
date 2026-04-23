from app.drawing import smooth_point, erase_segments

def test_smooth_point_without_previous():
    x, y = smooth_point(10, 20, None)
    assert x == 10.0
    assert y == 20.0

def test_smooth_point_with_previous():
    x, y = smooth_point(10, 20, (0, 0))
    assert x == 4.0
    assert y == 8.0

def test_erase_segments_removes_close_segment():
    segments = [
        {"points": [(10, 10), (12, 12)], "color": (255, 0, 0)},
        {"points": [(100, 100), (110, 110)], "color": (0, 255, 0)},
    ]
    result = erase_segments(segments, (11, 11), radius=10)
    assert len(result) == 1
    assert result[0]["color"] == (0, 255, 0)

def test_erase_segments_keeps_far_segments():
    segments = [
        {"points": [(100, 100), (110, 110)], "color": (0, 255, 0)},
    ]
    result = erase_segments(segments, (10, 10), radius=10)
    assert len(result) == 1