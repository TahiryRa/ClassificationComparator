"""
Helpers for GUI: parameter parsing and small utilities.
"""
import json
import shlex
import ast
from typing import Dict
import os
from typing import Optional

# Simple persistent GUI config stored at project root
_CONFIG_FILE = os.path.join(os.getcwd(), '.cc_gui_config.json')

def _load_config() -> Dict:
    try:
        if os.path.exists(_CONFIG_FILE):
            with open(_CONFIG_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception:
        pass
    return {}

def _save_config(cfg: Dict):
    try:
        with open(_CONFIG_FILE, 'w', encoding='utf-8') as f:
            json.dump(cfg, f)
    except Exception:
        pass

def get_last_dir(key: str, fallback: Optional[str] = None) -> Optional[str]:
    cfg = _load_config()
    val = cfg.get('last_dirs', {}).get(key)
    if val and os.path.isdir(val):
        return val
    return fallback

def set_last_dir(key: str, path: str):
    if not path:
        return
    d = path if os.path.isdir(path) else os.path.dirname(path)
    if not d:
        return
    cfg = _load_config()
    last = cfg.get('last_dirs', {})
    last[key] = d
    cfg['last_dirs'] = last
    _save_config(cfg)

def parse_model_params(s: str) -> Dict:
    """Parse a model parameters string.

    Accepts either a JSON object string (e.g. '{"n_neighbors": 5}') or
    whitespace-separated key=value pairs (supports quoted values).

    Returns a dict of parameters or raises ValueError on invalid input.
    """
    s = s.strip()
    if not s:
        return {}
    # Try JSON first
    if (s.startswith('{') and s.endswith('}')) or (s.startswith('[') and s.endswith(']')):
        try:
            obj = json.loads(s)
            if isinstance(obj, dict):
                return obj
            raise ValueError('JSON must contain an object with key-value pairs')
        except json.JSONDecodeError as e:
            raise ValueError(f'Invalid JSON for model parameters: {e}')

    # Fallback to key=value pairs using shlex to respect quotes
    try:
        parts = shlex.split(s)
    except ValueError as e:
        raise ValueError(f'Unable to parse parameters: {e}')

    params = {}
    for p in parts:
        if '=' not in p:
            raise ValueError(f'Parameter must be key=value: "{p}"')
        k, v = p.split('=', 1)
        k = k.strip()
        v = v.strip()
        if not k:
            raise ValueError(f'Empty parameter name in "{p}"')
        # Try to literal_eval the value to get numbers/bools/lists
        try:
            v_parsed = ast.literal_eval(v)
        except (ValueError, SyntaxError):
            v_parsed = v
        params[k] = v_parsed
    return params
