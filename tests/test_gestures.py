import numpy as np
from app.gestures import distance, angle

def test_distance():
    p1 = np.array([0, 0])
    p2 = np.array([3, 4])
    assert distance(p1, p2) == 5.0

def test_angle_90_degrees():
    j1 = np.array([1.0, 0.0, 0.0])
    j2 = np.array([0.0, 0.0, 0.0])
    j3 = np.array([0.0, 1.0, 0.0])
    result = angle(j1, j2, j3)
    assert round(result, 1) == 90.0

def test_angle_180_degrees():
    j1 = np.array([-1.0, 0.0, 0.0])
    j2 = np.array([0.0, 0.0, 0.0])
    j3 = np.array([1.0, 0.0, 0.0])
    result = angle(j1, j2, j3)
    assert round(result, 1) == 180.0