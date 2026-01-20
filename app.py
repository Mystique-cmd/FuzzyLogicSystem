
import streamlit as st
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import plotly.graph_objects as go

from fuzzy_irrigation import create_fuzzy_system

def plot_membership_functions(variable, title):
    """
    Plots the membership functions for a given variable using Plotly.
    """
    fig = go.Figure()
    for term in variable.terms:
        fig.add_trace(go.Scatter(x=variable.universe, y=variable[term].mf, mode='lines', name=term))
    fig.update_layout(title=title, xaxis_title=variable.label, yaxis_title='Membership')
    return fig

def main():
    """
    Main function to run the Streamlit application.
    """
    st.set_page_config(page_title="Fuzzy Logic Irrigation System", layout="wide")
    st.title("Fuzzy Logic Irrigation System")
    st.write("This application uses fuzzy logic to determine the optimal amount of water to irrigate crops based on soil moisture, temperature, and humidity.")

    # Create the fuzzy system
    irrigation_system = create_fuzzy_system()
    irrigation_simulation = ctrl.ControlSystemSimulation(irrigation_system)

    # Convert antecedents and consequents to lists for easier access
    antecedents_list = list(irrigation_system.antecedents)
    consequents_list = list(irrigation_system.consequents)

    # Sidebar for user inputs
    st.sidebar.header("Input Parameters")
    soil_moisture_input = st.sidebar.slider("Soil Moisture (%)", 0, 100, 35)
    temperature_input = st.sidebar.slider("Temperature (°C)", 0, 50, 32)
    humidity_input = st.sidebar.slider("Humidity (%)", 0, 100, 30)

    # Set inputs
    irrigation_simulation.input['soil_moisture'] = soil_moisture_input
    irrigation_simulation.input['temperature'] = temperature_input
    irrigation_simulation.input['humidity'] = humidity_input

    # Compute the result
    irrigation_simulation.compute()
    irrigation_level = irrigation_simulation.output['irrigation']

    # Display the result
    st.header("Recommended Irrigation Level")
    st.metric(label="Irrigation", value=f"{irrigation_level:.2f}")

    # Display membership function plots
    st.header("Fuzzy Logic System Overview")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.plotly_chart(plot_membership_functions(antecedents_list[0], "Soil Moisture"), use_container_width=True)
    with col2:
        st.plotly_chart(plot_membership_functions(antecedents_list[1], "Temperature"), use_container_width=True)
    with col3:
        st.plotly_chart(plot_membership_functions(antecedents_list[2], "Humidity"), use_container_width=True)
    
    # Display the output variable and the result
    st.header("Irrigation Output")
    irrigation_output_fig = go.Figure()
    for term in consequents_list[0].terms:
        irrigation_output_fig.add_trace(go.Scatter(x=consequents_list[0].universe, y=consequents_list[0][term].mf, mode='lines', name=term))
    
    # Add the crisp output value
    irrigation_output_fig.add_trace(go.Scatter(x=[irrigation_level, irrigation_level], y=[0, 1], mode='lines', name='Crisp Output', line=dict(color='red', dash='dash')))
    
    irrigation_output_fig.update_layout(title="Irrigation Level and Membership Functions", xaxis_title="Irrigation", yaxis_title="Membership")
    st.plotly_chart(irrigation_output_fig, use_container_width=True)


if __name__ == '__main__':
    main()
