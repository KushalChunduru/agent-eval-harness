"""token counts -> USD, using configs/models.yaml price table."""
import yaml
from pathlib import Path

_CONFIG_PATH = Path(__file__).parent.parent / "configs" / "models.yaml"


def load_price_table() -> dict:
    with open(_CONFIG_PATH, encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    return {m["id"]: m for m in cfg["models"]}


def cost_usd(model_id: str, prompt_tokens: int, completion_tokens: int) -> float:
    prices = load_price_table()[model_id]
    return (
        prompt_tokens / 1000 * prices["price_per_1k_prompt"]
        + completion_tokens / 1000 * prices["price_per_1k_completion"]
    )
