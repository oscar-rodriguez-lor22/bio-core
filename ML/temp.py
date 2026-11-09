
@app.cell
def _(training_history, mo):
    if training_history:
        _summary = mo.md(
            f"""
            ## Training summary
            - Epochs run: {len(training_history)}
            - Final loss: {training_history[-1]['loss']:.4f}
            - Final accuracy: {training_history[-1]['accuracy']:.4f}
            """
        )
    else:
        _summary = mo.md("## Training summary\nNo training run yet.")

    return (_summary,)


@app.cell
def _(training_history, mo, pd):
    _history_df = pd.DataFrame(training_history)
    _training_table = mo.ui.table(_history_df)
    return (_history_df, training_table)


@app.cell
def _(training_history, mo, plt):
    _fig, _axes = plt.subplots(1, 2, figsize=(10, 4))

    if training_history:
        _epochs_plot = [row["epoch"] for row in _training_history]
        _losses = [row["loss"] for row in _training_history]
        _accuracies = [row["accuracy"] for row in _training_history]

        _axes[0].plot(_epochs_plot, _losses, marker="o")
        _axes[0].set_title("Loss")
        _axes[0].set_xlabel("Epoch")
        _axes[0].set_ylabel("Loss")

        _axes[1].plot(_epochs_plot, _accuracies, marker="o", color="green")
        _axes[1].set_title("Accuracy")
        _axes[1].set_xlabel("Epoch")
        _axes[1].set_ylabel("Accuracy")
    else:
        for _ax in _axes:
            _ax.text(0.5, 0.5, "No training data yet", ha="center", va="center")
            _ax.set_axis_off()

    plt.tight_layout()
    _plot_html = mo.as_html(_fig)
    return (_plot_html,)


@app.cell
def _(controls, _plot_html, status_message, _summary, _training_table, mo):
    mo.vstack(
        [
            mo.md("# Simple PyTorch Training Monitor"),
            controls,
            status_message,
            _summary,
            _plot_html,
            _training_table,
        ]
    )


if __name__ == "__main__":
    app.run()