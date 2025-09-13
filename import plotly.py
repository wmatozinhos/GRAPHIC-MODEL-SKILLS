import plotly.graph_objects as go

categories = [
    "Systems Development",
    "Project Management",
    "Equipment Maintenance",
    "System Analysis and Debugging",
    "Renewable Energy Innovation",
    "P&D",
]

values = [8.5, 9.8, 8, 9, 10,8.5]

fig = go.Figure(data=go.Scatterpolar(
    r=values + [values[0]],         # repete o primeiro valor
    theta=categories + [categories[0]],  # repete a primeira categoria
    fill='toself',
    line_color='blue',
    fillcolor='rgba(0, 0, 255, 0.3)'
))

fig.update_layout(
    polar=dict(
        radialaxis=dict(
            visible=True,
            range=[0, 10],
            tick0=0,     # começa no 0
            dtick=1      # intervalo de 1 em 1
        ),
        angularaxis=dict(
            categoryarray=categories
        )
    ),
    showlegend=False
)

fig.show()

# Graphic Model Skills Visualization

# This project visualizes various technical skills using a radar (polar) chart with Plotly.

# ## Features

# - Visualizes skills such as Systems Development, Project Management, Equipment Maintenance, and more.
# - Uses Plotly's `Scatterpolar` for an interactive radar chart.
# - Customizable categories and values.

# ## Requirements

# - Python 3.x
# - plotly

# ## Installation

# Install Plotly using pip:

# ```sh
# pip install plotly
# ```

# ## Usage

# Run the script:

# ```sh
# python "import plotly.py"
# ```

# This will display an interactive radar chart of the defined skills.

# ## Customization

# - Edit the `categories` and `values` lists in [import plotly.py](import%20plotly.py) to change the skills and their ratings.

# ## Author

# Wellington Luiz Fernandes Matozinhos

# ## License

# This project is for educational and personal use.

