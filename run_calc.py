#race distance time converter
import pandas as pd
import streamlit as st

# Example DataFrame with race distances
race_distances = pd.DataFrame({
    'Distance': ['1500m','3000m','5K', '10K', 'Half Marathon', 'Marathon']
})

# Streamlit dropdown menu
selected_distance = st.selectbox(
    "Select race distance:",
    race_distances['Distance']
)

#time of distance
time_input = st.text_input("Enter your time (HH:MM:SS):", "00:25:00")
h, m, s = map(int, time_input.split(':'))
total_seconds = h * 3600 + m * 60 + s

#1500m pace calculation TO 
if selected_distance == '1500m':
    total_seconds_3000M = total_seconds * 2.1714
    total_seconds_5K = total_seconds * 3.7555
    total_seconds_10K = total_seconds_5K * 2.0882
    total_seconds_half_marathon = total_seconds_10K * 2.2
    total_seconds_marathon = total_seconds_half_marathon * 2.103
    # Display results
    st.write(f"3000m time: {total_seconds_3000M//3600:02.0f}:{(total_seconds_3000M%3600)//60:02.0f}:{total_seconds_3000M%60:02.0f}")
    st.write(f"5K time: {total_seconds_5K//3600:02.0f}:{(total_seconds_5K%3600)//60:02.0f}:{total_seconds_5K%60:02.0f}")                                    
    st.write(f"10K time: {total_seconds_10K//3600:02.0f}:{(total_seconds_10K%3600)//60:02.0f}:{total_seconds_10K%60:02.0f}")
    st.write(f"Half Marathon time: {total_seconds_half_marathon//3600:02.0f}:{(total_seconds_half_marathon%3600)//60:02.0f}:{total_seconds_half_marathon%60:02.0f}")
    st.write(f"Marathon time: {total_seconds_marathon//3600:02.0f}:{(total_seconds_marathon%3600)//60:02.0f}:{total_seconds_marathon%60:02.0f}")
#3000m pace calculation TO
elif selected_distance == '3000m':
    total_seconds_1500M = total_seconds / 2.1714
    total_seconds_5K = total_seconds * 1.7307
    total_seconds_10K = total_seconds_5K * 2.0882
    total_seconds_half_marathon = total_seconds_10K * 2.2
    total_seconds_marathon = total_seconds_half_marathon * 2.103
    # Display results
    st.write(f"1500m time: {total_seconds_1500M//3600:02.0f}:{(total_seconds_1500M%3600)//60:02.0f}:{total_seconds_1500M%60:02.0f}")
    st.write(f"5K time: {total_seconds_5K//3600:02.0f}:{(total_seconds_5K%3600)//60:02.0f}:{total_seconds_5K%60:02.0f}")                                    
    st.write(f"10K time: {total_seconds_10K//3600:02.0f}:{(total_seconds_10K%3600)//60:02.0f}:{total_seconds_10K%60:02.0f}")
    st.write(f"Half Marathon time: {total_seconds_half_marathon//3600:02.0f}:{(total_seconds_half_marathon%3600)//60:02.0f}:{total_seconds_half_marathon%60:02.0f}")
    st.write(f"Marathon time: {total_seconds_marathon//3600:02.0f}:{(total_seconds_marathon%3600)//60:02.0f}:{total_seconds_marathon%60:02.0f}")            
#5K pace calculation TO
elif selected_distance == '5K':                 
    total_seconds_1500M = total_seconds / 3.7555
    total_seconds_3000M = total_seconds / 1.7307
    total_seconds_10K = total_seconds * 2.0882
    total_seconds_half_marathon = total_seconds_10K * 2.2
    total_seconds_marathon = total_seconds_half_marathon * 2.103
    # Display results
    st.write(f"1500m time: {total_seconds_1500M//3600:02.0f}:{(total_seconds_1500M%3600)//60:02.0f}:{total_seconds_1500M%60:02.0f}")
    st.write(f"3000m time: {total_seconds_3000M//3600:02.0f}:{(total_seconds_3000M%3600)//60:02.0f}:{total_seconds_3000M%60:02.0f}")                                    
    st.write(f"10K time: {total_seconds_10K//3600:02.0f}:{(total_seconds_10K%3600)//60:02.0f}:{total_seconds_10K%60:02.0f}")
    st.write(f"Half Marathon time: {total_seconds_half_marathon//3600:02.0f}:{(total_seconds_half_marathon%3600)//60:02.0f}:{total_seconds_half_marathon%60:02.0f}")
    st.write(f"Marathon time: {total_seconds_marathon//3600:02.0f}:{(total_seconds_marathon%3600)//60:02.0f}:{total_seconds_marathon%60:02.0f}")
#10K pace calculation TO
elif selected_distance == '10K':            
    total_seconds_5K = total_seconds / 2.0882
    total_seconds_1500M = total_seconds_5K / 3.7555
    total_seconds_3000M = total_seconds_5K / 1.7307
    total_seconds_half_marathon = total_seconds * 1.1
    total_seconds_marathon = total_seconds_half_marathon * 2.103
    # Display results
    st.write(f"1500m time: {total_seconds_1500M//3600:02.0f}:{(total_seconds_1500M%3600)//60:02.0f}:{total_seconds_1500M%60:02.0f}")
    st.write(f"3000m time: {total_seconds_3000M//3600:02.0f}:{(total_seconds_3000M%3600)//60:02.0f}:{total_seconds_3000M%60:02.0f}")                                    
    st.write(f"5K time: {total_seconds_5K//3600:02.0f}:{(total_seconds_5K%3600)//60:02.0f}:{total_seconds_5K%60:02.0f}")                                    
    st.write(f"Half Marathon time: {total_seconds_half_marathon//3600:02.0f}:{(total_seconds_half_marathon%3600)//60:02.0f}:{total_seconds_half_marathon%60:02.0f}")
    st.write(f"Marathon time: {total_seconds_marathon//3600:02.0f}:{(total_seconds_marathon%3600)//60:02.0f}:{total_seconds_marathon%60:02.0f}")
#Half Marathon pace calculation TO
elif selected_distance == 'Half Marathon':              
    total_seconds_10K = total_seconds / 1.1
    total_seconds_5K = total_seconds_10K / 2.0882
    total_seconds_1500M = total_seconds_5K / 3.7555
    total_seconds_3000M = total_seconds_5K / 1.7307
    total_seconds_marathon = total_seconds * 2.103
    # Display results
    st.write(f"1500m time: {total_seconds_1500M//3600:02.0f}:{(total_seconds_1500M%3600)//60:02.0f}:{total_seconds_1500M%60:02.0f}")
    st.write(f"3000m time: {total_seconds_3000M//3600:02.0f}:{(total_seconds_3000M%3600)//60:02.0f}:{total_seconds_3000M%60:02.0f}")                                    
    st.write(f"5K time: {total_seconds_5K//3600:02.0f}:{(total_seconds_5K%3600)//60:02.0f}:{total_seconds_5K%60:02.0f}")                                    
    st.write(f"10K time: {total_seconds_10K//3600:02.0f}:{(total_seconds_10K%3600)//60:02.0f}:{total_seconds_10K%60:02.0f}")
    st.write(f"Marathon time: {total_seconds_marathon//3600:02.0f}:{(total_seconds_marathon%3600)//60:02.0f}:{total_seconds_marathon%60:02.0f}")        
#Marathon pace calculation TO
# Marathon pace calculation TO
elif selected_distance == 'Marathon':       
    total_seconds_half_marathon = total_seconds / 2.103
    total_seconds_10K = total_seconds_half_marathon / 1.1
    total_seconds_5K = total_seconds_10K / 2.0882
    total_seconds_1500M = total_seconds_5K / 3.7555
    total_seconds_3000M = total_seconds_5K / 1.7307
    # Display results
    st.write(f"1500m time: {total_seconds_1500M//3600:02.0f}:{(total_seconds_1500M%3600)//60:02.0f}:{total_seconds_1500M%60:02.0f}")
    st.write(f"3000m time: {total_seconds_3000M//3600:02.0f}:{(total_seconds_3000M%3600)//60:02.0f}:{total_seconds_3000M%60:02.0f}")                                    
    st.write(f"5K time: {total_seconds_5K//3600:02.0f}:{(total_seconds_5K%3600)//60:02.0f}:{total_seconds_5K%60:02.0f}")                                    
    st.write(f"10K time: {total_seconds_10K//3600:02.0f}:{(total_seconds_10K%3600)//60:02.0f}:{total_seconds_10K%60:02.0f}")
    st.write(f"Half Marathon time: {total_seconds_half_marathon//3600:02.0f}:{(total_seconds_half_marathon%3600)//60:02.0f}:{total_seconds_half_marathon%60:02.0f}")
