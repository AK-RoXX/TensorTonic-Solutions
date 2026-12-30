import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    T = np.asarray(T, dtype=float)
    points = np.asarray(points, dtype=float)

    # convert single point into (1, 3)
    single_point = points.ndim == 1
    points = np.atleast_2d(points)

    # add homogeneous coordinate
    points_h = np.c_[points, np.ones(len(points))]

    # vectorized transformation
    result = points_h @ T.T

    # extract first 3 coordinates
    result = result[:, :3]

    return result[0] if single_point else result

'''
import numpy as np

def apply_homogeneous_transform(T: list, points: list) -> np.ndarray:
    """
    Returns transformed points with shape (3,) or (N, 3).
    """
    T = np.array(T, dtype=float)
    points = np.array(points, dtype=float)

    # handle single point
    single_point = points.ndim == 1

    if single_point:
        points = points.reshape(1, 3)

    # append homogeneous coordinate (1) to each point
    ones = np.ones((points.shape[0], 1))
    points_h = np.hstack((points, ones))

    # apply transformation
    transformed = (T @ points_h.T).T

    # return only x, y, z
    result = transformed[:, :3]

    # preserve original input shape
    return result[0] if single_point else result
'''