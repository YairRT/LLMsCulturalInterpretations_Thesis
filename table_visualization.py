# DB visualization script for the Sample and AIAnalysis tables
from rich.console import Console
from rich.table import Table
from app.db import get_session
from app.models.sample import Sample
from app.models.ai_analysis import AIAnalysis

console = Console()


def print_db_contents():
    session = get_session()

    '''
    # ── Samples ───────────────────────────────────────────────────────────────
    samples = session.query(Sample).all()
    sample_table = Table(title="Samples", show_lines=True)
    sample_table.add_column("ID", style="cyan", justify="right")
    sample_table.add_column("Tweet Text", max_width=60)
    sample_table.add_column("Label", style="green")
    sample_table.add_column("Has Emoji", justify="center")
    sample_table.add_column("Split", style="yellow")


    for row in samples:
        sample_table.add_row(
            str(row.id),
            row.tweet_text,
            row.label_tweet,
            ":white_check_mark:" if row.has_emoji else ":x:",
            row.split,
        )

    console.print(sample_table)
    '''

    # ── AI Analyses ───────────────────────────────────────────────────────────
    analyses = session.query(AIAnalysis).all()
    ai_table = Table(title="AI Analyses", show_lines=True)
    ai_table.add_column("ID", style="cyan", justify="right")
    ai_table.add_column("Tweet", style="cyan", justify="right")
    ai_table.add_column("Sample ID", justify="right")
    ai_table.add_column("Model", style="magenta")
    ai_table.add_column("Suggested Label", style="green")
    ai_table.add_column("Confidence", justify="right")
    #ai_table.add_column("Summary", max_width=40)
    #ai_table.add_column("Linguistic Cues", max_width=30)
    #ai_table.add_column("Emotional Signals", max_width=30)
    #ai_table.add_column("Ambiguity Note", max_width=30)
    #ai_table.add_column("Confidence Explanation", max_width=40)
    ai_table.add_column("Version", style="yellow")

    model_labels = {a.model_name for a in analyses}

    for row in [a for a in analyses]:
        ai_table.add_row(
            str(row.id),
            row.sample.tweet_text,
            str(row.sample_id),
            f"{row.model_name} ({row.version})",
            row.suggested_label,
            f"{row.confidence_score:.2f}",
            #row.summary,
            #row.linguistic_cues,
            #row.emotional_signals,
            #row.ambiguity_note or "-",
            #row.confidence_explanation or "-",
            row.version,
        )

    console.print(ai_table)

    session.close()


if __name__ == "__main__":
    print_db_contents()
