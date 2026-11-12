'''
Simple PyTorch training monitor demo.

This is a tiny but functional training dashboard that runs on synthetic data so you
can open the UI and see the training loop, metrics, and plotting behavior.
'''

import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell
def _():
    '''
    Dependency Handling
    '''
    import time
    import numpy as np
    import torch
    import torch.nn as nn
    import marimo as mo

    return mo, nn, np, torch


@app.cell
def _(mo):
    '''
    Setting up states. 
    States must be setup in a cell before being used in some other cell.
    '''
    get_status_message, set_status_message = mo.state("Waiting for training to begin.")
    return get_status_message, set_status_message


@app.cell
def _(get_status_message, mo):
    '''
    UI element placement
    '''
    # Training Control UI Elements
    epochs = mo.ui.slider(start=1, stop=20, step=1, value=5, label="Epochs")
    learning_rate = mo.ui.number(value=1e-2, step=1e-3, label="Learning rate")
    batch_size = mo.ui.slider(start=8, stop=128, step=8, value=32, label="Batch size")
    train_button = mo.ui.run_button(label="Train model" )
    reset_button = mo.ui.run_button(label="Reset history")

    # Training history and status UI Elements
    status_message_ui = mo.md(f"**Status:** {get_status_message()}")

    ui_elements = mo.vstack(
        [
            mo.md("## Training controls"),
            epochs,
            learning_rate,
            batch_size,
            mo.hstack([train_button, reset_button]),
            mo.md("## Training Status/History"),
            status_message_ui,
        ]
    )
    ui_elements
    return batch_size, epochs, learning_rate, reset_button, train_button


@app.cell
def _(mo, nn, np, torch):
    '''
    Model Logic
    '''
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

    def train_model(epoch_count, learning_rate_value, batch_size_value):
        x, y = _generate_data()
        model = RNAClassifier16s()
        optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate_value)
        loss_fn = nn.CrossEntropyLoss()

        history = []

        with mo.status.progress_bar(total=100, title="Training Progress", show_eta=True, show_rate=True, completion_title="Training Complete", remove_on_exit=False) as bar:
            for epoch_i in range(1, epoch_count + 1):
                model.train()
                epoch_loss = 0.0
                epoch_acc = 0.0
                batches = 0

                for i in range(0, len(x), batch_size_value):
                    xb = x[i : i + batch_size_value]
                    yb = y[i : i + batch_size_value]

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

                    history.append({
                        "epoch": epoch_i,
                        "loss": epoch_loss / max(1, batches),
                        "accuracy": epoch_acc / max(1, batches),
                    })

                bar.update(increment=1)

    return (train_model,)


@app.cell
def _(
    batch_size,
    epochs,
    learning_rate,
    reset_button,
    set_status_message,
    train_button,
    train_model,
):
    '''
    Button functionality
    '''

    if train_button.value:
        print("train button clicked")
        set_status_message("Training in progress...")
        history = train_model(epochs.value, learning_rate.value, batch_size.value)
        print("training complete")
    
        '''
        #start = time.time()
        #elapsed = time.time() - start
        #final_loss = history[-1]["loss"]
        #final_accuracy = history[-1]["accuracy"]
        #set_status_message(f"Training complete in **{elapsed:.2f}s**. Final loss: **{final_loss:.4f}**, final accuracy: **{final_accuracy:.4f}**.")
        #print(f"Training complete in **{elapsed:.2f}s**. Final loss: **{final_loss:.4f}**, final accuracy: **{final_accuracy:.4f}**.")
        '''

    elif reset_button.value:
        print("training has been reset")
        set_status_message("Training has been reset")
    return


if __name__ == "__main__":
    app.run()
