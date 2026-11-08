'''
General PyTorch training monitor

This notebook is meant to be a reusable template for training dashboards.
You can plug in your own model-building, data-loading, and evaluation logic,
while keeping a consistent UI for tracking loss and accuracy over epochs.

The notebook intentionally keeps the training flow general enough to work
across many model-training settings.
'''

import marimo as mo

app = mo.App(
    title="General Model Training Monitor",
    description="Track training loss and accuracy for a generic PyTorch model training loop.",
)


@app.cell
def _():
    import time
    from dataclasses import dataclass

    import numpy as np
    import pandas as pd
    import torch
    import torch.nn as nn
    import torch.optim as optim

    return (mo, time, dataclass, np, pd, torch, nn, optim)


@app.cell
def _(dataclass, mo):
    @dataclass
    class TrainingConfig:
        epochs: int = 5
        learning_rate: float = 1e-3
        batch_size: int = 32
        max_steps_per_epoch: int | None = None
        device: str = "cpu"
        dataset_name: str = "Custom dataset"

    return (TrainingConfig,)


@app.cell
def _(mo):
    # --- Training controls ---
    # These values are intentionally generic so they can be reused across many model settings.
    import marimo as mo

    _epochs = mo.ui.slider(start=1, stop=100, step=1, value=5, label="Training epochs")
    learning_rate = mo.ui.number(value=1e-3, step=1e-4, label="Learning rate")
    batch_size = mo.ui.slider(start=8, stop=256, step=8, value=32, label="Batch size")
    dataset_name = mo.ui.text(value="Custom dataset", label="Dataset name")
    max_steps = mo.ui.number(value=0, step=1, label="Max steps per epoch (0 = all)")
    train_button = mo.ui.run_button(label="Train model")
    reset_button = mo.ui.button(label="Reset history")

    controls = mo.vstack(
        [
            mo.md("## Training controls"),
            _epochs,
            learning_rate,
            batch_size,
            dataset_name,
            max_steps,
            mo.hstack([train_button, reset_button]),
        ]
    )

    return (
        _epochs,
        learning_rate,
        batch_size,
        dataset_name,
        max_steps,
        train_button,
        reset_button,
        controls,
    )


@app.cell
def _(mo, np, torch, nn, optim):
    # --- Replace these with your own model/data logic ---
    # The goal is to keep this notebook generic so you can plug in almost any PyTorch training setup.

    def build_model():
        # Replace this with your real model constructor.
        # Example: return MyModel(...)
        model = nn.Sequential(
            nn.Linear(10, 32),
            nn.ReLU(),
            nn.Linear(32, 1),
        )
        return model

    def build_dataset(n_samples: int = 512, input_dim: int = 10):
        # Synthetic example dataset for demonstration only.
        # Replace this with your actual training data loader or dataset.
        x = np.random.randn(n_samples, input_dim).astype(np.float32)
        y = (x[:, 0] * 2.0 - 0.5).reshape(-1, 1).astype(np.float32)
        return torch.tensor(x), torch.tensor(y)

    def make_dataloader(x, y, batch_size: int):
        dataset = list(zip(x, y))
        return torch.utils.data.DataLoader(dataset, batch_size=batch_size, shuffle=True)

    def compute_accuracy(predictions, targets, threshold: float = 0.5):
        # This is a generic classification-style proxy for the example workflow.
        # Replace this with your real metric computation when training a real model.
        pred_binary = (predictions >= threshold).float()
        target_binary = (targets >= threshold).float()
        correct = (pred_binary == target_binary).float().mean().item()
        return correct

    def run_training_loop(config: TrainingConfig):
        """Run a single training process using generic hooks.

        To adapt this notebook to a specific project, replace the model/data
        functions above and keep the same high-level structure:
        - build_model()
        - build_dataset() / make_dataloader()
        - compute_accuracy(...)
        """
        model = build_model()
        model.to(config.device)

        optimizers = optim.Adam(model.parameters(), lr=config.learning_rate)
        loss_fn = nn.MSELoss()

        x, y = build_dataset()
        x = x.to(config.device)
        y = y.to(config.device)

        loader = make_dataloader(x, y, batch_size=config.batch_size)

        epoch_history = []
        for _epoch in range(1, config.epochs + 1):
            model.train()
            running_loss = 0.0
            running_acc = 0.0
            steps = 0

            for batch_x, batch_y in loader:
                if config.max_steps_per_epoch and steps >= config.max_steps_per_epoch:
                    break

                optimizers.zero_grad()
                logits = model(batch_x)
                loss = loss_fn(logits, batch_y)
                loss.backward()
                optimizers.step()

                running_loss += loss.item()
                running_acc += compute_accuracy(logits.detach(), batch_y.detach())
                steps += 1

            batch_count = max(1, steps)
            epoch_history.append(
                {
                    "epoch": _epoch,
                    "loss": running_loss / batch_count,
                    "accuracy": running_acc / batch_count,
                    "dataset": config.dataset_name,
                    "learning_rate": config.learning_rate,
                    "batch_size": config.batch_size,
                }
            )

        return epoch_history

    return (
        build_model,
        build_dataset,
        make_dataloader,
        compute_accuracy,
        run_training_loop,
    )


@app.cell
def _(mo, pd, time, torch):
    training_history = []
    _status_text = mo.md("**Status:** Waiting for training to begin.")
    _last_run_summary = {}

    return (training_history, _status_text, _last_run_summary)


@app.cell
def _(mo, train_button, reset_button, _epochs, learning_rate, batch_size, dataset_name, max_steps, TrainingConfig, training_history, _status_text, run_training_loop):
    if reset_button.value:
        training_history.clear()
        _status_text = mo.md("**Status:** History reset.")

    if train_button.value:
        config = TrainingConfig(
            epochs=int(_epochs.value),
            learning_rate=float(learning_rate.value),
            batch_size=int(batch_size.value),
            dataset_name=str(dataset_name.value),
            max_steps_per_epoch=None if int(max_steps.value) == 0 else int(max_steps.value),
        )

        start_time = time.time()
        _status_text = mo.md(f"**Status:** Training started for **{config.epochs}** epochs on **{config.dataset_name}**.")
        epoch_history = run_training_loop(config)
        training_history.extend(epoch_history)
        elapsed = time.time() - start_time

        _last_run_summary = {
            "dataset": config.dataset_name,
            "epochs": config._epochs,
            "learning_rate": config.learning_rate,
            "batch_size": config.batch_size,
            "elapsed_seconds": round(elapsed, 3),
            "final_loss": epoch_history[-1]["loss"],
            "final_accuracy": epoch_history[-1]["accuracy"],
        }

        _status_text = mo.md(
            f"**Status:** Training complete. Final loss = **{_last_run_summary['final_loss']:.4f}**, "
            f"final accuracy = **{_last_run_summary['final_accuracy']:.4f}** "
            f"in **{_last_run_summary['elapsed_seconds']}s**."
        )

    return (_status_text, training_history, _last_run_summary)


@app.cell
def _(mo, training_history, status_text, _last_run_summary):
    # Show a compact summary of the last training run.
    summary = mo.md(
        f"""
        ## Training summary
        - Status: {status_text}
        - Dataset: {_last_run_summary.get('dataset', 'N/A')}
        - Epochs: {_last_run_summary.get('epochs', 'N/A')}
        - Final loss: {_last_run_summary.get('final_loss', 'N/A')}
        - Final accuracy: {_last_run_summary.get('final_accuracy', 'N/A')}
        """
    )

    return (summary,)


@app.cell
def _(mo, pd, training_history):
    history_df = pd.DataFrame(training_history)
    training_table = mo.ui.table(history_df)
    return (history_df, training_table)


@app.cell
def _(mo, training_history):
    # Simple visual summary of the training curve.
    # This is a lightweight example; for a real dashboard you may prefer Plotly or Altair.
    import matplotlib.pyplot as plt

    fig, (ax_loss, ax_acc) = plt.subplots(1, 2, figsize=(10, 4))

    if training_history:
        _epochs = [row["epoch"] for row in training_history]
        losses = [row["loss"] for row in training_history]
        accuracies = [row["accuracy"] for row in training_history]

        ax_loss.plot(_epochs, losses, marker="o")
        ax_loss.set_title("Loss by epoch")
        ax_loss.set_xlabel("Epoch")
        ax_loss.set_ylabel("Loss")

        ax_acc.plot(_epochs, accuracies, marker="o", color="green")
        ax_acc.set_title("Accuracy by epoch")
        ax_acc.set_xlabel("Epoch")
        ax_acc.set_ylabel("Accuracy")
    else:
        ax_loss.text(0.5, 0.5, "No training data yet", ha="center", va="center")
        ax_acc.text(0.5, 0.5, "No training data yet", ha="center", va="center")

    plt.tight_layout()
    training_plot = mo.as_html(fig)
    return (training_plot,)


@app.cell
def _(mo, controls, _status_text, summary, training_table, training_plot):
    mo.vstack(
        [
            mo.md("# General Training Dashboard"),
            controls,
            _status_text,
            summary,
            training_plot,
            training_table,
        ]
    )


if __name__ == "__main__":
    app.run()