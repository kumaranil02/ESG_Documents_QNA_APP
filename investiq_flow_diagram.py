import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, Arrow
import matplotlib.lines as mlines

fig, ax = plt.subplots(1, 1, figsize=(20, 16))
ax.set_xlim(0, 20)
ax.set_ylim(0, 16)
ax.axis('off')

colors = {
    'ui': '#E8F5E8',
    'app': '#E3F2FD', 
    'service': '#FFF3E0',
    'external': '#F3E5F5',
    'storage': '#E0F2F1',
    'data': '#FCE4EC'
}

def create_box(ax, x, y, width, height, text, color):
    box = FancyBboxPatch((x, y), width, height,
                        boxstyle="round,pad=0.1",
                        facecolor=color,
                        edgecolor='black',
                        linewidth=2)
    ax.add_patch(box)
    ax.text(x + width/2, y + height/2, text, 
           ha='center', va='center', fontsize=9, weight='bold')

def create_arrow(ax, x1, y1, x2, y2, label='', color='black'):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle='->', color=color, lw=2))
    if label:
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        ax.text(mid_x, mid_y, label, ha='center', va='center', 
               fontsize=8, bbox=dict(boxstyle="round,pad=0.2", 
               facecolor='white', alpha=0.9))

# Title
ax.text(10, 15.5, 'InvestIQ Financial Research Q&A - Complete Architecture Flow', 
        ha='center', va='center', fontsize=18, weight='bold')

# User Interface Layer
create_box(ax, 1, 14, 3, 1, 'Streamlit Web UI\n(app.py)', colors['ui'])
create_box(ax, 5, 14, 3, 1, 'User Input\n(Question)', colors['ui'])
create_box(ax, 9, 14, 3, 1, 'Feedback System\n(👍/👎)', colors['ui'])

# Application Layer
create_box(ax, 2, 12, 4, 1, 'RAG Pipeline\n(rag.py)', colors['app'])
create_box(ax, 7, 12, 4, 1, 'Database Utils\n(db_utils.py)', colors['app'])
create_box(ax, 12, 12, 4, 1, 'Data Ingestion\n(ingest.py)', colors['app'])

# Processing Services
create_box(ax, 1, 10, 3, 1, 'Hybrid Search\n(Keyword + Semantic)', colors['service'])
create_box(ax, 5, 10, 3, 1, 'Prompt Builder\n(Context + Query)', colors['service'])
create_box(ax, 9, 10, 3, 1, 'LLM Interface\n(OpenAI GPT-4o-mini)', colors['service'])
create_box(ax, 13, 10, 3, 1, 'PDF Processing\n(PyPDF2)', colors['service'])
create_box(ax, 17, 10, 2.5, 1, 'Text Chunking\n(NLTK)', colors['service'])

# External Services
create_box(ax, 1, 8, 3, 1, 'OpenAI API\n(Embeddings & LLM)', colors['external'])
create_box(ax, 5, 8, 3, 1, 'SentenceTransformers\n(all-MiniLM-L6-v2)', colors['external'])
create_box(ax, 9, 8, 3, 1, 'Elasticsearch\n(Vector Search)', colors['external'])
create_box(ax, 13, 8, 3, 1, 'PostgreSQL\n(Conversations)', colors['external'])
create_box(ax, 17, 8, 2.5, 1, 'Docker\n(Orchestration)', colors['external'])

# Data Storage Layer
create_box(ax, 2, 6, 4, 1, 'Elasticsearch Index\n(finance_paper_qna)', colors['storage'])
create_box(ax, 7, 6, 4, 1, 'PostgreSQL Tables\n(conversations, feedback)', colors['storage'])
create_box(ax, 12, 6, 4, 1, 'PDF Documents\n(42 Research Papers)', colors['storage'])
create_box(ax, 17, 6, 2.5, 1, 'JSON Data\n(Processed)', colors['storage'])

# Data Flow - Ingestion Process
create_arrow(ax, 14, 12, 14.5, 11, 'Process', 'blue')
create_arrow(ax, 14.5, 10, 14, 9, 'Store', 'blue')
create_arrow(ax, 14, 8, 14, 7, 'Index', 'blue')

# Data Flow - Query Process
create_arrow(ax, 6.5, 14, 4, 13, 'Query', 'green')
create_arrow(ax, 4, 12, 2.5, 11, 'Search', 'green')
create_arrow(ax, 2.5, 10, 6.5, 11, 'Results', 'green')
create_arrow(ax, 7, 10, 10.5, 11, 'Generate', 'green')
create_arrow(ax, 10.5, 12, 8.5, 13, 'Response', 'green')

# Feedback Flow
create_arrow(ax, 10.5, 14, 9, 13, 'Feedback', 'purple')
create_arrow(ax, 9, 12, 14.5, 9, 'Store', 'purple')

plt.tight_layout()
plt.savefig('investiq_architecture_flow.png', dpi=300, bbox_inches='tight')
plt.show()

print("InvestIQ Architecture Flow Diagram saved as 'investiq_architecture_flow.png'")