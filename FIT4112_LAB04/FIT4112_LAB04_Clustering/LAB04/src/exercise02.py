import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

def fit_kmeans(X, k, random_state=42):
    """Trả đối tượng KMeans đã fit, n_init=10."""
    raise NotImplementedError('TODO fit_kmeans')

def evaluate_clusters(X, labels):
    """Trả điểm silhouette trung bình."""
    raise NotImplementedError('TODO evaluate_clusters')

def summarize_clusters(data, labels):
    """DataFrame trung bình theo Cluster, loại Customer_ID."""
    raise NotImplementedError('TODO summarize_clusters')