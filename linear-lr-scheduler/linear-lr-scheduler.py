def linear_lr(step: int, total_steps: int, initial_lr: float, final_lr: float = 0.0, warmup_steps: int = 0) -> float:
    """
    Returns the learning rate as a float.
    """
    # training completed or no training steps
    if total_steps == 0 or step >= total_steps:
        return float(final_lr)

    # linear warmup
    if warmup_steps > 0 and step < warmup_steps:
        return float(initial_lr * step / warmup_steps)

    # linear decay
    progress = (step - warmup_steps) / (total_steps - warmup_steps)

    lr = initial_lr + progress * (final_lr - initial_lr)

    return float(lr)
