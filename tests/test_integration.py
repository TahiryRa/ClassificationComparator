"""
Integration tests for the full pipeline.
"""
import pytest
import tempfile
import os
from pathlib import Path


class TestEndToEnd:
    """End-to-end integration tests."""

    def test_full_classification_pipeline(self):
        """Test complete classification pipeline."""
        from core import run_classification

        result = run_classification(
            dataset='iris',
            model_name='logreg',
            params={},
            test_size=0.2,
            missing='mean',
            scaling='standard',
            roc=False
        )

        assert all(key in result for key in ['model', 'y_test', 'y_pred', 'metrics'])
        assert result['metrics']['accuracy'] > 0.7

    def test_multiple_models_comparison(self):
        """Test running multiple models for comparison."""
        from core import run_classification

        models_to_test = ['logreg', 'knn', 'dt']
        results = {}

        for model_name in models_to_test:
            result = run_classification(
                dataset='iris',
                model_name=model_name,
                params={},
                test_size=0.2,
                missing='mean',
                scaling='standard',
                roc=False
            )
            results[model_name] = result['metrics']['accuracy']

        assert all(acc > 0.7 for acc in results.values())


class TestDataExport:
    """Test data export functionality."""

    def test_export_metrics(self):
        """Test exporting metrics to file."""
        from evaluation import export_metrics
        import tempfile

        metrics = {
            'accuracy': 0.95,
            'precision': 0.93,
            'recall': 0.94,
            'f1_score': 0.935
        }

        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            temp_path = f.name

        try:
            export_metrics(metrics, temp_path)
            assert os.path.exists(temp_path)
            assert os.path.getsize(temp_path) > 0
        finally:
            if os.path.exists(temp_path):
                os.unlink(temp_path)
