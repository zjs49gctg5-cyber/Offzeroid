import numpy as np
from scipy.ndimage import median_filter,gaussian_filter1d as sm,binary_closing
def runs(f):
 return np.flatnonzero(np.diff(np.r_[0,binary_closing(f>0,structure=np.ones(5)),0])).reshape(-1,2)
