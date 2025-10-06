#Notes from Nishant

#Topic Analysis Professional Visualizations
    #The data was mostly clean
    #The data was mostly complete
    #The data was mostly accurate   
    #The data was mostly consistent
    #The data was mostly reliable
    #The data was mostly valid
    #The data was mostly well-formed


import pandas as pd
import re
from textblob import TextBlob
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from wordcloud import WordCloud
import warnings
warnings.filterwarnings('ignore')

# Set clean, professional styling
plt.style.use('default')
sns.set_style("whitegrid")
plt.rcParams.update({
    'font.size': 11,
    'font.family': 'sans-serif',
    'axes.labelsize': 12,
    'axes.titlesize': 14,
    'xtick.labelsize': 10,
    'ytick.labelsize': 10,
    'legend.fontsize': 10,
    'figure.titlesize': 16,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'grid.alpha': 0.3,
    'figure.facecolor': 'white'
})

# Clean color palette
COLORS = {
    'primary': '#2E86AB',
    'secondary': '#A23B72', 
    'accent': '#F18F01',
    'positive': '#27AE60',
    'negative': '#E74C3C',
    'neutral': '#95A5A6',
    'light_blue': '#85C1E9',
    'light_green': '#82E0AA',
    'light_red': '#F1948A'
}

# Load your data (keeping original functionality intact)
df = pd.read_excel("reviews.xlsx")

# Define your custom topic categories with keywords (unchanged)
TOPIC_KEYWORDS = {
    'Convenience': [
        'easy', 'simple', 'convenient', 'quick', 'fast', 'smooth', 'effortless',
        'hassle', 'difficult', 'complicated', 'slow', 'lag', 'delay', 'time consuming'
    ],
    'End-to-End Encryption': [
        'encryption', 'encrypted', 'secure', 'security', 'safe', 'protect', 'protection',
        'hack', 'hacked', 'breach', 'unsafe', 'insecure', 'vulnerable', 'leak'
    ],
    'Privacy': [
        'privacy', 'private', 'personal', 'confidential', 'anonymous', 'hidden',
        'public', 'exposed', 'visible', 'share', 'sharing', 'track', 'tracking', 'spy'
    ],
    'Accessibility': [
        'accessible', 'disability', 'blind', 'deaf', 'voice', 'text size', 'font',
        'hard to use', 'cannot see', 'cannot hear', 'difficult to read', 'small text'
    ],
    'Feasibility': [
        'works', 'working', 'function', 'reliable', 'stable', 'available',
        'crash', 'bug', 'error', 'fail', 'broken', 'not working', 'problem', 'issue'
    ],
    'Trusted Platform': [
        'trust', 'trusted', 'reliable', 'dependable', 'reputation', 'brand',
        'doubt', 'suspicious', 'unreliable', 'untrusted', 'sketchy', 'questionable'
    ],
    'Interface': [
        'interface', 'design', 'layout', 'ui', 'ux', 'look', 'appearance', 'theme',
        'ugly', 'bad design', 'confusing', 'messy', 'cluttered', 'poor design'
    ],
    'User Friendly': [
        'user friendly', 'intuitive', 'easy to use', 'navigate', 'understand',
        'confusing', 'hard to use', 'complicated', 'not intuitive', 'difficult'
    ],
    'Cost Effective': [
        'free', 'cost', 'price', 'cheap', 'affordable', 'money', 'expensive',
        'costly', 'paid', 'subscription', 'fee', 'charge', 'billing'
    ]
}

# Core functions (unchanged functionality)
def classify_topic(review_text, keywords_dict):
    review_lower = str(review_text).lower()
    topic_scores = {}
    
    for topic, keywords in keywords_dict.items():
        score = 0
        for keyword in keywords:
            if keyword in review_lower:
                score += review_lower.count(keyword)
        topic_scores[topic] = score
    
    return topic_scores

def get_sentiment(text):
    polarity = TextBlob(str(text)).sentiment.polarity
    if polarity > 0.1:
        return 'Positive'
    elif polarity < -0.1:
        return 'Negative'
    else:
        return 'Neutral'

def get_sentiment_score(text):
    return TextBlob(str(text)).sentiment.polarity

#Applying the sentiment analysis
df['sentiment'] = df['review'].apply(get_sentiment)
df['sentiment_score'] = df['review'].apply(get_sentiment_score)

#Classifhing the each review into topics (unchanged)
topic_results = []

for index, row in df.iterrows():
    review = row['review']
    rating = row['rating']
    sentiment = row['sentiment']
    sentiment_score = row['sentiment_score']
    
    topic_scores = classify_topic(review, TOPIC_KEYWORDS)
    
    mentioned_topics = [topic for topic, score in topic_scores.items() if score > 0]
    
    if not mentioned_topics:
        mentioned_topics = ['General']
    
    for topic in mentioned_topics:
        topic_results.append({
            'review_id': index,
            'topic': topic,
            'sentiment': sentiment,
            'sentiment_score': sentiment_score,
            'rating': rating,
            'review_text': review[:100] + "..." if len(str(review)) > 100 else review
        })

topic_df = pd.DataFrame(topic_results)

#Print the original analysis
print("="*60)
print("CUSTOM TOPIC ANALYSIS RESULTS")
print("="*60)

topic_counts = topic_df['topic'].value_counts()
print("\n1. TOPIC DISTRIBUTION:")
print(topic_counts)

#Sentiment breakdown by topic
print("\n2. SENTIMENT BY TOPIC:")
print("="*40)

topic_sentiment_summary = {}

for topic in TOPIC_KEYWORDS.keys():
    topic_data = topic_df[topic_df['topic'] == topic]
    
    if len(topic_data) > 0:
        sentiment_counts = topic_data['sentiment'].value_counts()
        avg_sentiment = topic_data['sentiment_score'].mean()
        avg_rating = topic_data['rating'].mean()
        
        print(f"\n{topic.upper()}:")
        print(f"  Total mentions: {len(topic_data)}")
        print(f"  Average rating: {avg_rating:.2f}")
        print(f"  Average sentiment score: {avg_sentiment:.3f}")
        print("  Sentiment breakdown:")
        
        total = len(topic_data)
        for sentiment in ['Positive', 'Neutral', 'Negative']:
            count = sentiment_counts.get(sentiment, 0)
            percentage = (count / total) * 100
            print(f"    {sentiment}: {count} ({percentage:.1f}%)")
        
        topic_sentiment_summary[topic] = {
            'positive': sentiment_counts.get('Positive', 0),
            'neutral': sentiment_counts.get('Neutral', 0),  
            'negative': sentiment_counts.get('Negative', 0),
            'avg_sentiment': avg_sentiment,
            'total': len(topic_data)
        }
    else:
        print(f"\n{topic.upper()}: No mentions found")

#Clean Visulaisation to remove clutter

def create_clean_summary_dashboard():
    """Create a clean, professional dashboard with key insights"""
    
    #Create a clean 2x2 dashboard
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 10))
    fig.patch.set_facecolor('white')
    
    #1. Top 6 Topics (Clean Bar Chart)
    topic_counts_plot = topic_df['topic'].value_counts().head(6)
    
    bars = ax1.bar(range(len(topic_counts_plot)), topic_counts_plot.values, 
                   color=COLORS['primary'], alpha=0.8, width=0.6)
    
    #Add value labels
    for i, (bar, value) in enumerate(zip(bars, topic_counts_plot.values)):
        ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,
                str(value), ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    ax1.set_title('Top 6 Most Discussed Topics', fontsize=14, fontweight='bold', pad=20)
    ax1.set_xlabel('Topics', fontsize=11)
    ax1.set_ylabel('Number of Reviews', fontsize=11)
    ax1.set_xticks(range(len(topic_counts_plot)))
    ax1.set_xticklabels([label.replace(' ', '\n') for label in topic_counts_plot.index], 
                        fontsize=9, ha='center')
    ax1.grid(axis='y', alpha=0.3)
    
    #2. Overall Sentiment Distribution (Clean Pie)
    sentiment_counts = topic_df['sentiment'].value_counts()
    colors_pie = [COLORS['positive'], COLORS['neutral'], COLORS['negative']]
    
    wedges, texts, autotexts = ax2.pie(sentiment_counts.values, 
                                      labels=sentiment_counts.index,
                                      autopct='%1.1f%%', 
                                      colors=colors_pie, 
                                      startangle=90,
                                      textprops={'fontsize': 10})
    
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    ax2.set_title('Overall Sentiment Distribution', fontsize=14, fontweight='bold', pad=20)
    
    #3. Average Sentiment by Topic (Top 6)
    topics_with_data = [topic for topic in topic_sentiment_summary.keys() 
                       if topic_sentiment_summary[topic]['total'] > 0][:6]
    
    if topics_with_data:
        avg_sentiments = [topic_sentiment_summary[topic]['avg_sentiment'] for topic in topics_with_data]
        colors_sentiment = [COLORS['light_green'] if score > 0.05 else 
                          COLORS['light_red'] if score < -0.05 else 
                          COLORS['light_blue'] for score in avg_sentiments]
        
        bars = ax3.barh(topics_with_data, avg_sentiments, color=colors_sentiment, alpha=0.8)
        
        # Add value labels
        for i, (bar, value) in enumerate(zip(bars, avg_sentiments)):
            ax3.text(value + (0.005 if value >= 0 else -0.005), 
                    bar.get_y() + bar.get_height()/2,
                    f'{value:.3f}', ha='left' if value >= 0 else 'right', 
                    va='center', fontweight='bold', fontsize=9)
        
        ax3.axvline(x=0, color='black', linestyle='-', alpha=0.3)
        ax3.set_title('Average Sentiment Score by Topic', fontsize=14, fontweight='bold', pad=20)
        ax3.set_xlabel('Sentiment Score', fontsize=11)
        ax3.grid(axis='x', alpha=0.3)
    
    #4. Rating Distribution (Clean)
    rating_counts = topic_df['rating'].value_counts().sort_index()
    
    bars = ax4.bar(rating_counts.index, rating_counts.values, 
                  color=COLORS['accent'], alpha=0.8, width=0.6)
    
    for bar, value in zip(bars, rating_counts.values):
        ax4.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 5,
                str(value), ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    ax4.set_title('Rating Distribution', fontsize=14, fontweight='bold', pad=20)
    ax4.set_xlabel('Rating', fontsize=11)
    ax4.set_ylabel('Count', fontsize=11)
    ax4.grid(axis='y', alpha=0.3)
    
    plt.suptitle('Topic Analysis Dashboard', fontsize=18, fontweight='bold', y=0.95)
    plt.tight_layout()
    plt.show()

def create_interactive_topic_overview():
    """Create a clean, interactive overview using Plotly"""
    
    #Get top 8 topics for better readability
    topic_counts_plot = topic_df['topic'].value_counts().head(8)
    
    #Create interactive bar chart
    fig = go.Figure(data=[
        go.Bar(
            x=topic_counts_plot.index,
            y=topic_counts_plot.values,
            marker_color=COLORS['primary'],
            marker_line_color='white',
            marker_line_width=1,
            hovertemplate='<b>%{x}</b><br>Reviews: %{y}<br><extra></extra>',
            text=topic_counts_plot.values,
            textposition='outside',
            textfont=dict(size=12, color='black')
        )
    ])
    
    fig.update_layout(
        title={
            'text': 'Interactive Topic Distribution',
            'x': 0.5,
            'xanchor': 'center',
            'font': {'size': 20, 'color': '#2C3E50'}
        },
        xaxis_title='Topics',
        yaxis_title='Number of Reviews',
        font=dict(family='Arial', size=12),
        plot_bgcolor='white',
        paper_bgcolor='white',
        xaxis=dict(tickangle=45),
        height=500,
        margin=dict(l=50, r=50, t=80, b=100)
    )
    
    fig.show()

def create_sentiment_analysis_chart():
    """Create a focused sentiment analysis visualization"""
    
    #Get topics with significant mentions (>30)
    significant_topics = [topic for topic in topic_sentiment_summary.keys() 
                         if topic_sentiment_summary[topic]['total'] > 30]
    
    if significant_topics:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
        fig.patch.set_facecolor('white')
        
        # Stacked bar chart
        positive_counts = [topic_sentiment_summary[topic]['positive'] for topic in significant_topics]
        neutral_counts = [topic_sentiment_summary[topic]['neutral'] for topic in significant_topics]
        negative_counts = [topic_sentiment_summary[topic]['negative'] for topic in significant_topics]
        
        x_pos = np.arange(len(significant_topics))
        width = 0.8
        
        ax1.bar(x_pos, positive_counts, width, label='Positive', 
               color=COLORS['positive'], alpha=0.8)
        ax1.bar(x_pos, neutral_counts, width, bottom=positive_counts, 
               label='Neutral', color=COLORS['neutral'], alpha=0.8)
        ax1.bar(x_pos, negative_counts, width, 
               bottom=np.array(positive_counts) + np.array(neutral_counts),
               label='Negative', color=COLORS['negative'], alpha=0.8)
        
        ax1.set_title('Sentiment Distribution by Topic', fontsize=14, fontweight='bold', pad=20)
        ax1.set_xlabel('Topics', fontsize=11)
        ax1.set_ylabel('Number of Reviews', fontsize=11)
        ax1.set_xticks(x_pos)
        ax1.set_xticklabels([topic.replace(' ', '\n') for topic in significant_topics], 
                           fontsize=9, ha='center')
        ax1.legend(loc='upper right')
        ax1.grid(axis='y', alpha=0.3)
        
        #Sentiment percentages
        total_counts = [topic_sentiment_summary[topic]['total'] for topic in significant_topics]
        positive_pct = [p/t*100 for p, t in zip(positive_counts, total_counts)]
        negative_pct = [n/t*100 for n, t in zip(negative_counts, total_counts)]
        
        ax2.scatter(positive_pct, negative_pct, s=total_counts, alpha=0.6, 
                   color=COLORS['secondary'])
        
        for i, topic in enumerate(significant_topics):
            ax2.annotate(topic.split()[0], (positive_pct[i], negative_pct[i]),
                        xytext=(5, 5), textcoords='offset points', fontsize=9)
        
        ax2.set_title('Sentiment Balance Analysis', fontsize=14, fontweight='bold', pad=20)
        ax2.set_xlabel('Positive Sentiment %', fontsize=11)
        ax2.set_ylabel('Negative Sentiment %', fontsize=11)
        ax2.grid(alpha=0.3)
        
        plt.tight_layout()
        plt.show()

def create_top_topics_wordcloud():
    """Create word clouds for top 4 topics only"""
    
    #Get top 4 topics with most mentions
    top_topics = [topic for topic in topic_sentiment_summary.keys() 
                 if topic_sentiment_summary[topic]['total'] > 50][:4]
    
    if len(top_topics) > 0:
        fig, axes = plt.subplots(2, 2, figsize=(16, 10))
        fig.patch.set_facecolor('white')
        axes = axes.flatten()
        
        colors = [COLORS['primary'], COLORS['secondary'], COLORS['accent'], COLORS['positive']]
        
        for i, topic in enumerate(top_topics):
            topic_reviews = topic_df[topic_df['topic'] == topic]['review_text'].str.cat(sep=' ')
            
            if topic_reviews.strip():
                wordcloud = WordCloud(
                    width=400, height=300,
                    background_color='white',
                    colormap='viridis',
                    max_words=30,
                    relative_scaling=0.5,
                    random_state=42
                ).generate(topic_reviews)
                
                axes[i].imshow(wordcloud, interpolation='bilinear')
                axes[i].set_title(f'{topic}', fontsize=14, fontweight='bold', pad=15)
                axes[i].axis('off')
        
        #Hide unused subplots
        for j in range(len(top_topics), 4):
            axes[j].axis('off')
        
        plt.suptitle('Key Topics Word Clouds', fontsize=18, fontweight='bold', y=0.95)
        plt.tight_layout()
        plt.show()

#Execute clean visualizations
print("\n" + "="*60)
print("CREATING CLEAN, PROFESSIONAL VISUALIZATIONS")
print("="*60)

print("\n1. Creating Summary Dashboard...")
create_clean_summary_dashboard()

print("\n2. Creating Interactive Overview...")
create_interactive_topic_overview()

print("\n3. Creating Sentiment Analysis...")
create_sentiment_analysis_chart()

print("\n4. Creating Word Clouds...")
create_top_topics_wordcloud()

#Save results (unchanged functionality)
output_data = []
for topic in TOPIC_KEYWORDS.keys():
    topic_data = topic_df[topic_df['topic'] == topic]
    if len(topic_data) > 0:
        sentiment_counts = topic_data['sentiment'].value_counts()
        output_data.append({
            'Topic': topic,
            'Total_Mentions': len(topic_data),
            'Positive': sentiment_counts.get('Positive', 0),
            'Neutral': sentiment_counts.get('Neutral', 0),
            'Negative': sentiment_counts.get('Negative', 0),
            'Avg_Sentiment_Score': topic_data['sentiment_score'].mean(),
            'Avg_Rating': topic_data['rating'].mean()
        })

results_summary_df = pd.DataFrame(output_data)
results_summary_df.to_excel('topic_sentiment_analysis.xlsx', index=False)

print(f"\n3. DETAILED RESULTS:")
print("="*40)
print("Results saved to 'topic_sentiment_analysis.xlsx'")
print("\nSummary Table:")
print(results_summary_df.to_string(index=False))

print("\n" + "="*60)
print("CLEAN ANALYSIS COMPLETE!")
print("="*60)