"""
Unit tests for core classification and regression functionality.
"""
import pytest
import numpy as np
from sklearn.datasets import load_iris, load_wine
from sklearn.model_selection import train_test_split

# Import functions to test
from core import run_classification, run_regression
from data_loader import load_dataset


class TestDataLoader:
    """Test data loading functionality."""

    def test_load_iris(self):
        """Test loading iris dataset."""
        X, y, target_names = load_dataset('iris')
        assert X is not None
        assert y is not None
        assert len(target_names) == 3
        assert X.shape[0] == 150

    def test_load_wine(self):
        """Test loading wine dataset."""
        X, y, target_names = load_dataset('wine')
        assert X is not None
        assert y is not None
        assert len(target_names) == 3

    def test_load_breast_cancer(self):
        """Test loading breast cancer dataset."""
        X, y, target_names = load_dataset('breast_cancer')
        assert X is not None
        assert y is not None
        assert len(target_names) == 2


class TestClassification:
    """Test classification functionality."""

    def test_run_classification_logreg(self):
        """Test classification with logistic regression."""
        result = run_classification(
            dataset='iris',
            model_name='logreg',
            params={},
            test_size=0.2,
            missing='mean',
            scaling='standard',
            roc=False
        )

        assert 'model' in result
        assert 'y_test' in result
        assert 'y_pred' in result
        assert 'metrics' in result
        assert 'accuracy' in result['metrics']
        assert 0 <= result['metrics']['accuracy'] <= 1

    def test_run_classification_knn(self):
        """Test classification with KNN."""
        result = run_classification(
            dataset='wine',
            model_name='knn',
            params={'n_neighbors': 5},
            test_size=0.3,
            missing='mean',
            scaling='minmax',
            roc=False
        )

        assert result is not None
        assert 'accuracy' in result['metrics']

    def test_run_classification_rf(self):
        """Test classification with Random Forest."""
        result = run_classification(
            dataset='iris',
            model_name='rf',
            params={'n_estimators': 10, 'random_state': 42},
            test_size=0.2,
            missing='mean',
            scaling='none',
            roc=False
        )

        assert result is not None
        assert result['metrics']['accuracy'] > 0.8


class TestPreprocessing:
    """Test data preprocessing."""

    def test_preprocessing_with_scaling(self):
        """Test that preprocessing with scaling works."""
        from preprocessing import preprocess_data

        X = np.random.rand(100, 4)
        X_processed = preprocess_data(X, missing_strategy='mean', scaling='standard')

        assert X_processed is not None
        assert X_processed.shape == X.shape

    def test_preprocessing_without_scaling(self):
        """Test preprocessing without scaling."""
        from preprocessing import preprocess_data

        X = np.random.rand(100, 4)
        X_processed = preprocess_data(X, missing_strategy='mean', scaling=None)

        assert X_processed is not None
        assert X_processed.shape == X.shape


class TestModelRegistry:
    """Test model registry functionality."""

    def test_get_model_labels(self):
        """Test getting model labels."""
        from model_registry import get_model_labels

        clf_labels = get_model_labels('classification')
        assert isinstance(clf_labels, dict)
        assert 'logreg' in clf_labels
        assert 'knn' in clf_labels
        assert 'rf' in clf_labels

        reg_labels = get_model_labels('regression')
        assert isinstance(reg_labels, dict)

    def test_dataset_labels(self):
        """Test dataset labels."""
        from model_registry import DATASET_LABELS

        assert 'iris' in DATASET_LABELS
        assert 'wine' in DATASET_LABELS
        assert 'breast_cancer' in DATASET_LABELS


class TestConfiguration:
    """Test configuration management."""

    def test_config_loading(self):
        """Test that configuration loads properly."""
        from config import Config

        config = Config()
        assert config.DEFAULT_TEST_SIZE > 0
        assert config.DEFAULT_TEST_SIZE < 1
        assert config.DEFAULT_RANDOM_STATE is not None

    def test_config_directories(self):
        """Test that required directories are created."""
        from config import Config

        Config.ensure_directories()
        assert Config.CACHE_DIR.exists()
        assert Config.LOG_DIR.exists()
