from pathlib import Path
import joblib
from scipy.sparse import load_npz

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "model_bundle"

_bundle = {}

def get_bundle():

    if _bundle:
        return _bundle

    _bundle["model"] = joblib.load(MODEL_DIR / "ALSModel.joblib")
    _bundle["user_to_index"] = joblib.load(MODEL_DIR / "user_to_index.joblib")
    _bundle["item_to_index"] = joblib.load(MODEL_DIR / "item_to_index.joblib")
    _bundle["index_to_item"] = joblib.load(MODEL_DIR / "index_to_item.joblib")
    _bundle["user_item_matrix"] = load_npz(MODEL_DIR / "user_item_matrix.npz")

    return _bundle