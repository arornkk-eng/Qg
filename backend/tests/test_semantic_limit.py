import numpy as np
import pytest

from backend.segmentation.semantic_service import _limit_instances, _TargetInstance


def test_semantic_instances_are_limited_to_seven_by_score():
    mask = np.ones((1, 1), dtype=bool)
    instances = [
        _TargetInstance("bottle", "瓶子", score / 10, mask, [0, 0, 0, 0])
        for score in range(10)
    ]

    limited = _limit_instances(instances)

    assert len(limited) == 7
    assert [item.score for item in limited] == pytest.approx(
        [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3]
    )
