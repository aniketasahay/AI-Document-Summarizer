from transformers import pipeline

# Load summarization pipeline
summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

# Example input text (replace this with any long article or paragraph)
text = """
Artificial Intelligence (AI) is transforming industries by enabling machines to perform tasks
that typically require human intelligence. From healthcare to finance, AI applications are
everywhere, improving efficiency and decision-making. However, challenges such as ethics,
bias, and job displacement remain critical issues.
"""

# Generate summary
summary = summarizer(text, max_length=120, min_length=30, do_sample=False)

print("Summary:", summary[0]['summary_text'])
# Print the summary