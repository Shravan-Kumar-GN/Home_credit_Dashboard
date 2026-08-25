import plotly.express as px


def create_bar_chart(df, x, y, title):
    return px.bar(df, x=x, y=y, title=title)


def create_histogram(df, column, title):
    return px.histogram(df, x=column, title=title)


def create_scatter_chart(df, x, y, title, color=None):
    return px.scatter(
        df,
        x=x,
        y=y,
        color=color,
        title=title
    )


def create_line_chart(df, x, y, title):
    return px.line(df, x=x, y=y, title=title)