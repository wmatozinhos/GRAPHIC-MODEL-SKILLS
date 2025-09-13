import plotly.graph_objects as go

categories = [
    "Systems Development",
    "Project Management",
    "Equipment Maintenance",
    "System Analysis and Debugging",
    "Renewable Energy Innovation"
]

values = [8, 8, 7, 7, 8]

fig = go.Figure(data=go.Scatterpolar(
    r=values + [values[0]],
    theta=categories + [categories[0]],
    fill='toself',
    line_color='blue',                # Border color changed to blue
    fillcolor='rgba(0, 0, 255, 0.2)'   # Fill color changed to transparent blue
))

fig.update_layout(
    polar=dict(
        radialaxis=dict(visible=True, range=[0, 10])
    ),
    showlegend=False
)

fig.show()
