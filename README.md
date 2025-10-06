# WhatsApp Sentiment Analytics

A comprehensive sentiment analysis and topic modeling system for WhatsApp user reviews, providing insights into user perceptions and feedback patterns.

## Project Overview

This project analyzes approximately 2,440 WhatsApp review entries to identify key topics and sentiment patterns through advanced natural language processing techniques.

## Features

### Topic Classification
- **Nine Custom Topics**: Feasibility, Privacy, Convenience, Interface, Cost Effectiveness, Accessibility, End-to-End Encryption, User Friendly, and General
- **Keyword-based Classification**: Automated topic assignment using domain-specific keywords
- **Comprehensive Coverage**: Analysis of all major aspects of WhatsApp functionality

### Sentiment Analysis
- **TextBlob Integration**: Polarity-based sentiment scoring
- **Three-tier Classification**: Positive (>0.1), Negative (<-0.1), and Neutral sentiment categories
- **Topic-specific Sentiment**: Individual sentiment analysis for each identified topic

### Visualizations

#### Static Visualizations (Matplotlib/Seaborn)
- Topic distribution bar charts
- Sentiment distribution pie charts
- Average sentiment scores by topic
- Rating distribution analysis
- Word clouds for top topics

#### Interactive Visualizations (Plotly)
- Dynamic topic distribution overview
- Interactive sentiment breakdown by topic
- Scatter plot analysis for topics with >30 mentions

## Technical Implementation

### Dependencies
- **pandas**: Data manipulation and analysis
- **TextBlob**: Natural language processing and sentiment analysis
- **matplotlib & seaborn**: Static data visualization
- **plotly**: Interactive visualization components
- **wordcloud**: Text visualization
- **numpy**: Numerical computing

### Data Processing Pipeline
1. **Data Import**: Excel file processing with pandas
2. **Text Preprocessing**: Review text cleaning and normalization
3. **Topic Classification**: Keyword-based categorization system
4. **Sentiment Analysis**: TextBlob polarity calculation
5. **Visualization Generation**: Multi-format chart creation

## Results Summary

### Topic Distribution
- **Feasibility**: 797 mentions (32.7%)
- **General**: 696 mentions (28.5%)
- **Privacy**: 332 mentions (13.6%)
- **Convenience**: 187 mentions (7.7%)
- **Interface**: 136 mentions (5.6%)

### Key Insights
- Feasibility and general functionality are primary user concerns
- Privacy discussions represent significant portion of feedback
- Convenience and interface design are important secondary factors

## Installation and Usage

### Prerequisites
```bash
pip install -r Requirements.txt
```

### Running the Analysis
```bash
python main.py
```

### Output Files
- `topic_sentiment_analysis.xlsx`: Processed data with topic and sentiment classifications
- `whatsapp_analysis_report.txt`: Comprehensive analysis report
- `Images/`: Generated visualization files

## Project Structure
```
WhatsApp-Sentiment-Analytics/
├── main.py                          # Main analysis script
├── Requirements.txt                 # Python dependencies
├── reviews.xlsx                     # Source data
├── topic_sentiment_analysis.xlsx    # Processed results
├── whatsapp_analysis_report.txt     # Analysis report
├── Images/                          # Generated visualizations
└── README.md                        # Project documentation
```

## Data Quality Assessment

The analysis maintains high data quality standards:
- **Completeness**: Comprehensive coverage of review data
- **Accuracy**: Validated topic classification and sentiment scoring
- **Consistency**: Standardized processing methodology
- **Reliability**: Reproducible analysis pipeline

## Professional Standards

- **Clean Code**: Well-documented and maintainable Python implementation
- **Professional Styling**: Consistent visualization design with clean color palette
- **Comprehensive Documentation**: Detailed analysis reporting and methodology
- **Reproducible Results**: Standardized processing pipeline for consistent outcomes

## License

This project is available for educational and research purposes.
