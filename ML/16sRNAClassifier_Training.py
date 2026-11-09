'''
Simple PyTorch training monitor demo.

This is a tiny but functional training dashboard that runs on synthetic data so you
can open the UI and see the training loop, metrics, and plotting behavior.
'''

import marimo as mo

app = mo.App()

'''
Dependency handling
'''
@app.cell
def _():
    import time

    import matplotlib.pyplot as plt
    import marimo as mo
    import numpy as np
    import pandas as pd
    import torch
    import torch.nn as nn
    import torch.optim as optim

'''
Addition of UI elements in their initial state
'''
@app.cell
def _(mo):
    training_history, set_training_history = mo.state("No training run yet.")
    status_message, set_status_message = mo.state("Waiting for training to begin.") 

    # Training Control UI Elements
    epochs = mo.ui.slider(start=1, stop=20, step=1, value=5, label="Epochs")
    learning_rate = mo.ui.number(value=1e-2, step=1e-3, label="Learning rate")
    batch_size = mo.ui.slider(start=8, stop=128, step=8, value=32, label="Batch size")
    train_button = mo.ui.run_button(label="Train model")
    reset_button = mo.ui.button(label="Reset history")

    # Training history and status UI Elements
    training_history, set_training_history = mo.state("No training run yet.")
    status_message, o.stateegin.")  
    status_message_ui = mo.md(f"**Status:** {status_message()}")
    training_history_ui = mo.md(f"**Training history:** {training_history()}")

    ui_elements = mo.vstack(
        [
            mo.md("## Training controls"),
            epochs,
            learning_rate,
            batch_size,
            mo.hstack([train_button, reset_button]),
            mo.md("## Training Status/History"),
            status_message_ui,
            training_history_ui
        ]
    )

    ui_elements

'''
Model architecture and training loop
'''
@app.cell
def _():
    class RNAClassifier16s(nn.Module):
        def __init__(self):
            super().__init__()
            self.net = nn.Sequential(
                nn.Linear(4, 16),
                nn.ReLU(),
                nn.Linear(16, 2),
            )

        def forward(self, x):
            return self.net(x)

    def _generate_data(n_samples=256, feature_dim=4):
        x = np.random.randn(n_samples, feature_dim).astype(np.float32)
        y = (x[:, 0] + x[:, 1] > 0).astype(np.int64)
        return torch.tensor(x), torch.tensor(y)

    def train_model():
        _history = []
        x, y = _generate_data()
        model = RNAClassifier16s()
        optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate.value)
        loss_fn = nn.CrossEntropyLoss()

        history = []
        for epoch_i in range(1, epochs.value + 1):
            model.train()
            epoch_loss = 0.0
            epoch_acc = 0.0
            batches = 0

            for i in range(0, len(x), batch_size.value):
                xb = x[i : i + batch_size.value]
                yb = y[i : i + batch_size.value]

                optimizer.zero_grad()
                logits = model(xb)
                loss = loss_fn(logits, yb)
                loss.backward()
                optimizer.step()

                with torch.no_grad():
                    acc = (logits.argmax(-1) == yb).float().mean().item()

                epoch_loss += loss.item()
                epoch_acc += acc
                batches += 1

            _history.append({"epoch" : epoch_i, "loss" : epoch_loss / max(1, batches), "accuracy" : epoch_acc / max(1, batches)})

        return _history

    return (_history)

'''
Addition of UI element functionalities
'''
@app.cell
def _():
    if reset_button.value:
        set_training_history([])
        set_status_message("History reset")

    if train_button.value:
        print("training button pressed")
        set_status_message("Training in progress...")
        start = time.time()
        _history = train_model()
        set_training_history(_history)
        elapsed = time.time() - start
        _final_loss = _history[-1]["loss"]
        _final_acc = _history[-1]["accuracy"]
        set_status_message(f"Training complete in **{elapsed:.2f}s**. {_final_loss:.4f}**, final accuracy = **{_final_acc:.4f}**.")

if __name__ == "__main__":
    app.run()

'''
Issues with training_history and status_message states. 
Neither state updates as I would like it to. Fix issue then
move contents of temp.py here cell by cell for debuggin.
'''