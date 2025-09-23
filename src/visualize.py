import plotly.graph_objects as go
import plotly.io as pio
import pandas as pd
import numpy as np
import streamlit as st


class Visualizer:
    
    def __init__(self):
        self.bar_colors = {
            'Carbon': 'rgba(0, 0, 0, 0.3)', 
            'Renewables': 'rgba(20, 230, 118, 0.65)',
            'Water': 'rgba(0, 165, 255, 0.6)',
            'Suppliers': 'rgba(255, 242, 52, 0.7)',
            'Waste': 'rgba(254, 122, 0, 0.8)',
            'Gender': 'rgba(235, 7, 0, 0.55)'
        }
        self.font_style = "Open Sans"
        self.plotly_template = "plotly"
        pio.templates.default = self.plotly_template

    def bar_plot(self, df: pd.DataFrame, plot_title: str, box_format: str) -> go.Figure:
        """
        Template bar plot for the app
        """
        try:
            fig = go.Figure()

            # Create bar trace
            fig.add_trace(
                go.Bar(
                    x=df.columns,
                    y=df.iloc[1, :],
                    name='Percentages',
                    marker=dict(color=[self.bar_colors[i] for i in df.columns],
                                line=dict(color='rgba(0, 0, 0, 0.7)', width=2)),
                    yaxis='y',
                    width=0.4
                )
            )

            fig.add_trace(
                go.Bar(
                    x=df.columns, 
                    y=df.iloc[0, :], 
                    name='Values',
                    marker=dict(color=[self.bar_colors[i] for i in df.columns],
                                line=dict(color='rgba(0, 0, 0, 0.7)', width=1)),
                    yaxis='y2',
                    opacity=0,
                    width=0.1
                )
            )

            fig.add_trace(
                go.Scatter(
                    x=df.columns,
                    y=df.iloc[1, :]+df.iloc[1, :]*0.03,
                    mode='markers+lines',
                    marker=dict(color='rgba(211, 211, 211, 1)', size=11, line_width=2),
                    line=dict(color='rgba(30, 30, 30, 0.8)', width=2),
                    yaxis="y1",
                    hoverinfo="skip"
                )
            )

            annotations1 = []
            annotations2 = []
            for i in range(len(df.columns)):

                annotations1.append(
                    dict(
                        x=df.columns[i],
                        y=df.iloc[1, i],
                        xref="x",
                        yref="y",
                        text=f'<b>{df.iloc[1, i]:.2f}%</b>' if box_format == "float_ticks" else f'<b>{int(df.iloc[1, i])}%</b>',
                        font=dict(
                            family=self.font_style,
                            size=20
                        ),
                        align="center",
                        showarrow=False,
                        yshift=25,
                        opacity=1,
                    )
                )

                annotations2.append(
                    dict(
                        x=df.columns[i],
                        y=0 if df.iloc[1, i]>0.25*df.iloc[1, :].max() else -2,
                        xref="x",
                        yref="y2",
                        text=f'<b>{int(df.iloc[0, i])}</b>',
                        font=dict(
                            family=self.font_style,
                            size=20
                        ),
                        yanchor='bottom',
                        showarrow=False,
                        align="center",
                        opacity=1,
                ))

            # Create layout
            fig.update_layout(
                title=dict(
                    font=dict(
                        family=self.font_style,
                        size=18
                    ),
                    text=f'<b>{plot_title}</b>'
                ),
                xaxis=dict(
                    tickfont=dict(
                        family=self.font_style,
                        size=18
                    ),
                    tickmode="array",
                    tickvals=df.columns,
                    ticktext=["<b>"+tick.replace(' ', '<br>')+"</b>" for tick in df.columns],
                    tickwidth=3,
                    ticklabelposition="outside",
                    ticklen=33,
                ),
                yaxis=dict(
                    showgrid=False,
                    side="left",
                    scaleratio=1,
                    rangemode="nonnegative",
                    tickmode='auto',
                    nticks=5,
                    ticksuffix="%",
                    tickfont=dict(
                        family=self.font_style,
                        size=16
                    )
                ),
                yaxis2=dict(
                    overlaying="y",
                    side="right",
                    showgrid=False,
                    zeroline=False,
                    rangemode="nonnegative",
                    tickmode='auto',
                    nticks=5,
                    tickfont=dict(
                        family=self.font_style,
                        size=16
                    )
                ),
                showlegend=False,
                annotations=annotations1+annotations2
            )

            return fig
        except:
            return go.Figure()

    def bar_plot_2(self, df: pd.DataFrame, plot_title: str, x_font: int, box_format: str) -> go.Figure:
        """
        Template bar plot variant 2
        """
        try:
            fig = go.Figure()

            for i in range(len(df.columns)):
                # Create bar trace
                fig.add_trace(
                    go.Bar(
                        x=[df.columns[i]],
                        y=[df.iloc[1, i]],
                        name='Percentages',
                        marker=dict(color='rgba(34, 158, 153, 0.8)',
                                    line=dict(color='rgba(0, 0, 0, 0.7)', width=2)),
                        yaxis='y',
                        width=0.4
                    )
                )

                fig.add_trace(
                    go.Bar(
                        x=[df.columns[i]], 
                        y=[df.iloc[0, i]], 
                        name='Values',
                        marker=dict(color='rgba(34, 158, 153, 1)',
                                    line=dict(color='rgba(0, 0, 0, 0.7)', width=1)),
                        yaxis='y2',
                        opacity=0,
                        width=0.1
                    )
                )

            fig.add_trace(
                go.Scatter(
                    x=df.columns,
                    y=df.iloc[1, :] + df.iloc[1, :]*0.03,
                    mode='markers+lines',
                    marker=dict(color='rgba(211, 211, 211, 1)', size=11, line_width=2),
                    line=dict(color='rgba(30, 30, 30, 0.8)', width=2),
                    yaxis="y1",
                    hoverinfo="skip"
                )
            )

            annotations1 = []
            annotations2 = []
            for i in range(len(df.columns)):

                annotations1.append(
                    dict(
                        x=df.columns[i],
                        y=df.iloc[1, i],
                        xref="x",
                        yref="y",
                        text=f'<b>{df.iloc[1, i]:.2f}%</b>' if box_format == "float_ticks" else f'<b>{int(df.iloc[1, i])}%</b>',
                        font=dict(
                            family=self.font_style,
                            size=18
                        ),
                        align="center",
                        showarrow=False,
                        yshift=25,
                        opacity=1,
                    )
                )

                annotations2.append(
                    dict(
                        x=df.columns[i],
                        y=0 if df.iloc[1, i]>0.25*df.iloc[1, :].max() else -2,
                        xref="x",
                        yref="y2",
                        text=f'<b>{int(df.iloc[0, i])}</b>',
                        font=dict(
                            family=self.font_style,
                            size=12
                        ),
                        yanchor='bottom',
                        showarrow=False,
                        align="center",
                        opacity=1,
                ))

            # Create layout
            fig.update_layout(
                title=dict(
                    font=dict(
                        family=self.font_style,
                        size=18
                    ),
                    text=f'<b>{plot_title}</b>'
                ),
                xaxis=dict(
                    tickfont=dict(
                        family=self.font_style,
                        size=x_font
                    ),
                    tickmode="array",
                    tickvals=df.columns,
                    ticktext=["<b>"+tick.replace(' ', '<br>')+"</b>" for tick in df.columns],
                    tickwidth=3,
                    ticklabelposition="outside",
                    ticklen=33,
                    tickangle=0
                ),
                yaxis=dict(
                    showgrid=False,
                    side="left",
                    scaleratio=1,
                    rangemode="nonnegative",
                    tickmode='auto',
                    nticks=5,
                    ticksuffix="%",
                    tickfont=dict(
                        family=self.font_style,
                        size=14
                    )
                ),
                yaxis2=dict(
                    overlaying="y",
                    side="right",
                    showgrid=False,
                    zeroline=False,
                    rangemode="nonnegative",
                    tickmode='auto',
                    nticks=5,
                    tickfont=dict(
                        family=self.font_style,
                        size=14
                    )
                ),
                showlegend=False,
                annotations=annotations1+annotations2
            )

            return fig
        except:
            return go.Figure()

    def bar_plot_3(self, df: pd.DataFrame, plot_title: str, box_format: str) -> go.Figure:
        """
        Template bar plot variant 3
        """
        try:
            fig = go.Figure()

            for i in range(len(df.columns)):
                # Create bar trace
                fig.add_trace(
                    go.Bar(
                        x=[df.columns[i]],
                        y=[df.iloc[1, i]],
                        name='Percentages',
                        marker=dict(color=self.bar_colors[df.columns[i]],
                                    line=dict(color='rgba(0, 0, 0, 0.7)', width=2)),
                        yaxis='y',
                        width=0.4
                    )
                )

            fig.add_trace(
                go.Scatter(
                    x=df.columns,
                    y=df.iloc[1, :]+df.iloc[1, :]*0.03,
                    mode='markers+lines',
                    marker=dict(color='rgba(211, 211, 211, 1)', size=11, line_width=2),
                    line=dict(color='rgba(30, 30, 30, 0.8)', width=2),
                    yaxis="y",
                    hoverinfo="skip"
                )
            )

            annotations1 = []
            for i in range(len(df.columns)):

                annotations1.append(
                    dict(
                        x=df.columns[i],
                        y=df.iloc[1, i],
                        xref="x",
                        yref="y",
                        text=f'<b>{df.iloc[1, i]:.2f}%</b>' if box_format == "float_ticks" else f'<b>{int(df.iloc[1, i])}%</b>',
                        font=dict(
                            family=self.font_style,
                            size=20
                        ),
                        align="center",
                        showarrow=False,
                        yshift=25,
                        opacity=1,
                    )
                )

            # Create layout
            fig.update_layout(
                title=dict(
                    font=dict(
                        family=self.font_style,
                        size=18
                    ),
                    text=f'<b>{plot_title}</b>'
                ),
                xaxis=dict(
                    tickfont=dict(
                        family=self.font_style,
                        size=18
                    ),
                    tickmode="array",
                    tickvals=df.columns,
                    ticktext=["<b>"+tick.replace(' ', '<br>')+"</b>" for tick in df.columns],
                    tickwidth=3,
                    ticklabelposition="outside",
                    ticklen=33,
                ),
                yaxis=dict(
                    side="left",
                    showgrid=False,
                    zeroline=False,
                    rangemode="nonnegative",
                    tickmode='auto',
                    nticks=5,
                    ticksuffix="%",
                    tickfont=dict(
                        family=self.font_style,
                        size=16
                    )
                ),
                showlegend=False,
                annotations=annotations1
            )

            return fig
        except:
            return go.Figure()

    def plot_years(self, df: pd.DataFrame, theme: str = "") -> go.Figure:
        """
        Years scatter plot with connected lines
        """
        try:            
            # First sort chronologically
            df = df.sort_values(by='year', ascending=True).reset_index(drop=True)

            fig = go.Figure()
                
            fig.add_trace(
                go.Scatter(
                    x=df["year"],
                    y=df["Percentage"],
                    mode='markers+lines',
                    marker=dict(color='rgba(211, 211, 211, 1)', size=11, line_width=2, line=dict(color='rgba(40, 40, 40, 1)')),
                    line=dict(color='rgba(30, 30, 30, 0.3)', width=2),
                    yaxis="y1",
                    x0=1
                )
            )

            annotations1 = []
            last_year = None
            last_value = None

            for _, row in df.iterrows():
                year = row["year"]
                value = row["Percentage"]

                # only annotate points above threshold
                if value > 1.5 * df["Percentage"].mean():
                    if last_year is not None and year - last_year == 1:
                        # consecutive -> keep only the higher
                        if value > last_value:
                            # replace last annotation with current one
                            annotations1[-1] = dict(
                                x=year,
                                y=value,
                                text=f"{value}%",
                                font=dict(family=self.font_style, size=14, color="rgba(0,0,0,1)"),
                                showarrow=False,
                                yshift=25,
                                opacity=1,
                            )
                            last_year, last_value = year, value
                        # else: do nothing (keep the previous one)
                    else:
                        # not consecutive, safe to add
                        annotations1.append(
                            dict(
                                x=year,
                                y=value,
                                text=f"{value}%",
                                font=dict(family=self.font_style, size=14, color="rgba(0,0,0,1)"),
                                showarrow=False,
                                yshift=25,
                                opacity=1,
                            )
                        )
                        last_year, last_value = year, value
           

            # Create layout
            fig.update_layout(
                title=dict(
                    font=dict(
                        family=self.font_style,
                        size=18
                    ),
                    text=f'<b>Distinct<i>{theme}</i> targets percentage per year</b>'
                ),
                xaxis=dict(
                    showgrid=False,
                    tickfont=dict(
                        family=self.font_style,
                        size=14
                    ),
                    range=[df['year'].min()-1, df['year'].max()+1],
                    tickmode="array",
                    tickangle=90,
                    tickvals=df["year"][::2] if len(df['year']) > 20 else df["year"],  # every 2nd year,
                ),
                yaxis=dict(
                    showgrid=False,
                    zeroline=False,
                    side="left",
                    range=[df['Percentage'].min()-5, df['Percentage'].max()+10],
                    ticksuffix="%",
                    tickfont=dict(
                        family=self.font_style,
                        size=10
                    )
                ),
                showlegend=False,
                annotations=annotations1
            )

            return fig
        except:
            return go.Figure()

    def single_theme_companies_plot(self, df: pd.DataFrame, theme: str) -> go.Figure:
        """
        Plot companies for single ESG target
        """
        try:
            fig = go.Figure()
            
            fig.add_trace(
                go.Bar(
                    x=df['Percentage'],
                    y=df.index,
                    yaxis='y',
                    orientation='h',
                    marker=dict(color='rgba(34, 158, 153, 0.8)',
                                line=dict(color='rgba(0, 0, 0, 0.7)', width=2)),
                    width=0.4
                )
            )

            annotations1 = []
            for index, row in df.iterrows():
                
                annotations1.append(
                    dict(
                        x=row['Percentage'],
                        y=index,
                        xref="x",
                        yref="y",
                        text=f'<b>{row["Percentage"]}</b>%',
                        font=dict(
                            family=self.font_style,
                            size=14
                        ),
                        align="right",
                        xshift=35,
                        opacity=1,
                        showarrow=False
                    )
                )

            fig.update_layout(
                title=dict(
                    font=dict(
                        family=self.font_style,
                        size=16
                    ),
                    text=f'<b>Top 10 companies with their <i>{theme}</i> targets count</b>'
                ),
                xaxis=dict(
                    showgrid=False,
                    tickfont=dict(
                        family=self.font_style,
                        size=14
                    ),
                    ticksuffix="%"
                ),
                yaxis=dict(
                    showgrid=False,
                    side="left",
                    autorange="reversed",
                    tickfont=dict(
                        family=self.font_style,
                        size=14
                    )
                ),
                showlegend=False,
                annotations=annotations1,
            )
            
            return fig
        except:
            return go.Figure()

    def single_theme_subsectors_plot(self, df: pd.DataFrame, theme: str, x_font: int) -> go.Figure:
        """
        Plot subsectors for single ESG target
        """
        try:
            fig = go.Figure()

            fig.add_trace(
                go.Bar(
                    x=df.index, 
                    y=df.loc[:, 'Percentage'],
                    marker=dict(color='rgba(34, 158, 153, 0.8)',
                                line=dict(color='rgba(0, 0, 0, 0.7)', width=2)),
                    width=0.4,
                    yaxis='y',
                )
            )

            annotations1 = []
            for index, row in df.iterrows():

                annotations1.append(
                    dict(
                        x=index,
                        y=row['Percentage'],
                        xref="x",
                        yref="y",
                        text=f'<b>{row["Percentage"]}</b>%',
                        font=dict(
                            family=self.font_style,
                            size=18
                        ),
                        align="center",
                        yshift=20,
                        opacity=1,
                        showarrow=False,
                    )
                )

            # Create layout
            fig.update_layout(
                title=dict(
                    font=dict(
                        family=self.font_style,
                        size=16
                    ),
                    text=f'<b>Top 10 subsectors with their <i>{theme}</i> target count</b>'
                ),
                xaxis=dict(
                    tickfont=dict(
                        family=self.font_style,
                        size=x_font
                    ),
                    tickmode="array",
                    tickangle=0,
                    tickvals=df.index,
                    ticktext=["<b>"+tick.replace(' ', '<br>')+"</b>" for tick in df.index],
                    tickwidth=3,
                    ticklen=3
                ),
                yaxis=dict(
                    showgrid=False,
                    side="left",
                    zeroline=False,
                    tickfont=dict(
                        family=self.font_style,
                        size=14
                    ),
                    ticksuffix="%"
                ),
                showlegend=False,
                annotations=annotations1
            )

            return fig
        except:
            return go.Figure()

    @st.cache_data(show_spinner=False)
    def get_overview_plot_1_data(_self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Get data, and cache it, for overview_plot_1
        """
        chart_data = []
        for target in ['carbon', 'renewables', 'water', 'suppliers', 'waste', 'gender']:

            one_iter_data = [
                int(df[df[f'sentence-{target}'] == 1].Company.nunique()),
                round((df[df[f'sentence-{target}'] == 1].Company.nunique() / df.Company.nunique()) * 100, 0)
            ]

            chart_data.append(one_iter_data)

        chart_df = pd.DataFrame(
            {
                'Carbon': chart_data[0], 
                'Renewables': chart_data[1],
                'Water': chart_data[2],
                'Suppliers': chart_data[3],
                'Waste': chart_data[4],
                'Gender': chart_data[5]
            }
        )
        chart_df = chart_df.sort_values(by=0, axis='columns', ascending=False)
        return chart_df

    def overview_plot_1(self, df: pd.DataFrame) -> go.Figure:
        """
        First plot on overview page
        """
        try:
            chart_df = self.get_overview_plot_1_data(df)    
            fig = self.bar_plot(chart_df, "Companies with specific ESG thematic goals", "integer_ticks")
            return fig
        except:
            return go.Figure()

    @st.cache_data(show_spinner=False)
    def get_overview_plot_2_data(_self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Get data, and cache it, for overview_plot_2
        """
        chart_data = []
        for target in ['carbon', 'renewables', 'water', 'suppliers', 'waste', 'gender']:

            one_iter_data = [
                int(df[df[f'sentence-{target}'] == 1]['sector name #1 (NAICS)'].nunique()),
                round(df[df[f'sentence-{target}'] == 1]['sector name #1 (NAICS)'].nunique() / df['sector name #1 (NAICS)'].nunique() * 100, 0)
            ]
            chart_data.append(one_iter_data)

        chart_df = pd.DataFrame(
            {
                'Carbon': chart_data[0], 
                'Renewables': chart_data[1],
                'Water': chart_data[2],
                'Suppliers': chart_data[3],
                'Waste': chart_data[4],
                'Gender': chart_data[5]
            }
        )
        chart_df = chart_df.sort_values(by=0, axis='columns', ascending=False)
        return chart_df

    def overview_plot_2(self, df: pd.DataFrame) -> go.Figure:
        """
        Second plot on overview page
        """
        try:
            chart_df = self.get_overview_plot_2_data(df)
            fig = self.bar_plot(chart_df, "Subsectors with specific ESG thematic goals", "integer_ticks")
            return fig
        except:
            return go.Figure()

    @st.cache_data(show_spinner=False)
    def get_overview_plot_3_data(_self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Get data, and cache it, for overview_plot_3
        """
        df['sentence-carbon'] = df['sentence-carbon'].astype(int)
        df['sentence-renewables'] = df['sentence-renewables'].astype(int)
        df['sentence-water'] = df['sentence-water'].astype(int)
        df['sentence-suppliers'] = df['sentence-suppliers'].astype(int)
        df['sentence-waste'] = df['sentence-waste'].astype(int)
        df['sentence-gender'] = df['sentence-gender'].astype(int)

        all_targets = df[
            ~((df['sentence-carbon'] == 0) & 
            (df['sentence-renewables'] == 0) & 
            (df['sentence-water'] == 0) & 
            (df['sentence-suppliers'] == 0) & 
            (df['sentence-waste'] == 0) & 
            (df['sentence-gender'] == 0))
        ]

        carbon_targets_percent = int(round(all_targets['sentence-carbon'].sum() / len(all_targets) * 100, 0))
        renewables_targets_percent = int(round(all_targets['sentence-renewables'].sum() / len(all_targets) * 100, 0))
        water_targets_percent = int(round(all_targets['sentence-water'].sum() / len(all_targets) * 100, 0))
        suppliers_targets_percent = int(round(all_targets['sentence-suppliers'].sum() / len(all_targets) * 100, 0))
        waste_targets_percent = int(round(all_targets['sentence-waste'].sum() / len(all_targets) * 100, 0))
        gender_targets_percent = int(round(all_targets['sentence-gender'].sum() / len(all_targets) * 100, 0))

        chart_df = pd.DataFrame(
            {
                'Carbon': [int(round(all_targets['sentence-carbon'].sum(), 0)), carbon_targets_percent], 
                'Renewables': [int(round(all_targets['sentence-renewables'].sum(), 0)), renewables_targets_percent],
                'Water': [int(round(all_targets['sentence-water'].sum(), 0)), water_targets_percent],
                'Suppliers': [int(round(all_targets['sentence-suppliers'].sum(), 0)), suppliers_targets_percent],
                'Waste': [int(round(all_targets['sentence-waste'].sum(), 0)), waste_targets_percent],
                'Gender': [int(round(all_targets['sentence-gender'].sum(), 0)), gender_targets_percent]
            }
        )

        chart_df = chart_df.sort_values(by=0, axis='columns', ascending=False)
        return chart_df

    def overview_plot_3(self, df: pd.DataFrame) -> go.Figure:
        """
        Third plot on overview page
        """
        try:
            chart_df = self.get_overview_plot_3_data(df)
            fig = self.bar_plot_3(chart_df, "Percentage of distinct targets per theme", "integer_ticks")
            return fig
        except:
            return go.Figure()

    @st.cache_data(show_spinner=False)
    def get_overview_plot_4_data(_self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Get data, and cache it, for overview_plot_4
        """
        all_targets = df[
            ~((df['sentence-carbon']==0) & 
            (df['sentence-renewables']==0) & 
            (df['sentence-water']==0) & 
            (df['sentence-suppliers']==0) & 
            (df['sentence-waste']==0) & 
            (df['sentence-gender']==0))
        ]
            
        chart_df = pd.DataFrame(
            data=np.array([
                all_targets.Company.value_counts().head(10).values.tolist(),
                round(all_targets.Company.value_counts() / len(all_targets) * 100, 2).head(10).values.tolist()
            ]), 
            columns=all_targets.Company.value_counts().head(10).index.values.tolist()
        )

        # max_y_percent = round(chart_df.iloc[1, 0] + np.median(chart_df.iloc[1, :].values), 0)
        # max_y_values = round(chart_df.iloc[0, 0] + np.median(chart_df.iloc[0, :].values), 0)
        return chart_df

    def overview_plot_4(self, df: pd.DataFrame) -> go.Figure:
        """
        Fourth plot on overview page
        """
        try:
            chart_df = self.get_overview_plot_4_data(df)    
            fig = self.bar_plot_2(chart_df, "Top 10 companies in terms of distinct targets count and %", 12, "integer_ticks")
            return fig
        except:
            return go.Figure()

    @st.cache_data(show_spinner=False)
    def get_overview_plot_5_data(_self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Get data, and cache it, for overview_plot_5
        """
        primary_sector_df = df.loc[:, df.columns.str.startswith('sector name #1')]
        chart_data = primary_sector_df.fillna("No Data").value_counts().head(10)
        primary_sector_overall_count = primary_sector_df.fillna("No Data").value_counts().sum()

        chart_df = pd.DataFrame(
            data=np.array([
                chart_data.values.tolist(),
                round(chart_data / primary_sector_overall_count * 100, 2).head(10).values.tolist()
            ]), 
            columns=[col[0].strip() for col in chart_data.index.values.tolist()],
        )

        # max_y_percent = round(chart_df.iloc[1, 0] + np.median(chart_df.iloc[1, :].values), 0)
        # max_y_values = round(chart_df.iloc[0, 0] + np.median(chart_df.iloc[0, :].values), 0)
        return chart_df

    def overview_plot_5(self, df: pd.DataFrame) -> go.Figure:
        """
        Fifth plot on overview page
        """
        try:
            chart_df = self.get_overview_plot_5_data(df)
            fig = self.bar_plot_2(chart_df, "Top 10 subsectors in terms of distinct targets count and %", 10, "integer_ticks")
            return fig
        except:
            return go.Figure()

    #@st.cache_data(show_spinner=False)
    def get_single_theme_companies_data(_self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Get data, and cache it, for call_single_theme_companies_plot
        """
        theme_companies = pd.DataFrame(
            {
                "Count": df.Company.value_counts().head(10), 
                "Percentage": round(df.Company.value_counts().head(10) / df.Company.value_counts().sum() * 100, 2)
            }
        )
        return theme_companies

    def call_single_theme_companies_plot(self, df: pd.DataFrame, theme: str) -> go.Figure:
        """
        Call single_theme_companies_plot on prepared dataframe
        """
        try:
            theme_companies = self.get_single_theme_companies_data(df)
            fig = self.single_theme_companies_plot(theme_companies, theme)
            return fig
        except:
            return go.Figure()
    
    #@st.cache_data(show_spinner=False)
    def get_single_theme_subsectors_data(_self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Get data, and cache it, for call_single_theme_subsectors_plot
        """
        primary_sector_df = df.loc[:, df.columns.str.startswith('sector name #1')].squeeze()
        subsectors_df = pd.DataFrame(
            {
                "Count": primary_sector_df.fillna("No Data").value_counts().head(10),
                "Percentage": round(primary_sector_df.fillna("No Data").value_counts().head(10) / primary_sector_df.fillna("No Data").value_counts().sum() * 100, 2)
            }
        )
        return subsectors_df

    def call_single_theme_subsectors_plot(self, df: pd.DataFrame, theme: str) -> go.Figure:
        """
        Call single_theme_subsectors_plot on prepared dataframe
        """
        try:
            subsectors_df = self.get_single_theme_subsectors_data(df)
            fig = self.single_theme_subsectors_plot(subsectors_df, theme, 12)
            return fig
        except:
            return go.Figure()
        
@st.cache_resource(show_spinner=False)
def get_visualizer():
    return Visualizer()
    
    
    