import streamlit as st
import pandas as pd
from datetime import datetime, timedelta

# Set page configuration
st.set_page_config(
    page_title="SkyHigh Travels - HYD to GOI",
    page_icon="✈️",
    layout="wide"
)

# --- Data Setup ---
def get_flights_hyd_to_goi():
    return pd.DataFrame([
        {"id": "HG101", "airline": "IndiGo", "time": "06:00 AM", "duration": "1h 15m", "price": 4500},
        {"id": "HG102", "airline": "SpiceJet", "time": "10:30 AM", "duration": "1h 20m", "price": 4200},
        {"id": "HG103", "airline": "Air India", "time": "02:15 PM", "duration": "1h 10m", "price": 5000},
        {"id": "HG104", "airline": "Vistara", "time": "05:45 PM", "duration": "1h 15m", "price": 5500},
        {"id": "HG105", "airline": "IndiGo", "time": "09:00 PM", "duration": "1h 15m", "price": 4800},
    ])

def get_flights_goi_to_hyd():
    return pd.DataFrame([
        {"id": "GH201", "airline": "IndiGo", "time": "08:00 AM", "duration": "1h 15m", "price": 4600},
        {"id": "GH202", "airline": "Air India", "time": "12:00 PM", "duration": "1h 10m", "price": 5100},
        {"id": "GH203", "airline": "SpiceJet", "time": "04:30 PM", "duration": "1h 25m", "price": 4300},
        {"id": "GH204", "airline": "Vistara", "time": "07:15 PM", "duration": "1h 15m", "price": 5600},
        {"id": "GH205", "airline": "IndiGo", "time": "10:30 PM", "duration": "1h 15m", "price": 4700},
    ])

# --- UI Layout ---
st.title("✈️ SkyHigh Travels")
st.markdown("### Book your flights from Hyderabad (HYD) to Goa (GOI)")

# Date Selection
col1, col2 = st.columns(2)
with col1:
    dept_date = st.date_input("Departure Date", min_value=datetime.today())
with col2:
    return_date = st.date_input("Return Date", min_value=dept_date + timedelta(days=1))

st.divider()

# Flight Selection
col_out, col_in = st.columns(2)

flights_out = get_flights_hyd_to_goi()
flights_in = get_flights_goi_to_hyd()

def format_flight_option(row):
    return f"{row['airline']} | {row['time']} | {row['duration']} | ₹{row['price']}"

with col_out:
    st.subheader("🛫 Hyderabad → Goa")
    
    # Create a list of formatted strings for the radio button
    out_options = [format_flight_option(row) for index, row in flights_out.iterrows()]
    selected_out_str = st.radio("Select Departure Flight", out_options)
    
    # Find the selected row based on the string
    selected_out_idx = out_options.index(selected_out_str)
    selected_out_flight = flights_out.iloc[selected_out_idx]
    
    # Display as a card/info box
    st.info(f"Selected: {selected_out_flight['airline']} ({selected_out_flight['time']}) - ₹{selected_out_flight['price']}")

with col_in:
    st.subheader("🛬 Goa → Hyderabad")
    
    in_options = [format_flight_option(row) for index, row in flights_in.iterrows()]
    selected_in_str = st.radio("Select Return Flight", in_options)
    
    selected_in_idx = in_options.index(selected_in_str)
    selected_in_flight = flights_in.iloc[selected_in_idx]
    
    st.info(f"Selected: {selected_in_flight['airline']} ({selected_in_flight['time']}) - ₹{selected_in_flight['price']}")

st.divider()

# Booking Section
total_price = selected_out_flight['price'] + selected_in_flight['price']

st.subheader("💰 Booking Summary")
st.write(f"**Total Fare:** ₹{total_price}")

from fpdf import FPDF
import base64

def create_pdf(passenger_name, dept_date, return_date, out_flight, in_flight, total_price):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)
    
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="SkyHigh Travels - E-Ticket", ln=1, align='C')
    pdf.ln(10)
    
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Passenger Name: {passenger_name}", ln=1)
    pdf.ln(5)
    
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(200, 10, txt="Outbound Flight (HYD -> GOI)", ln=1)
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Date: {dept_date.strftime('%d %b %Y')}", ln=1)
    pdf.cell(200, 10, txt=f"Airline: {out_flight['airline']}", ln=1)
    pdf.cell(200, 10, txt=f"Time: {out_flight['time']}", ln=1)
    pdf.cell(200, 10, txt=f"Flight ID: {out_flight['id']}", ln=1)
    pdf.ln(5)
    
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(200, 10, txt="Return Flight (GOI -> HYD)", ln=1)
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Date: {return_date.strftime('%d %b %Y')}", ln=1)
    pdf.cell(200, 10, txt=f"Airline: {in_flight['airline']}", ln=1)
    pdf.cell(200, 10, txt=f"Time: {in_flight['time']}", ln=1)
    pdf.cell(200, 10, txt=f"Flight ID: {in_flight['id']}", ln=1)
    pdf.ln(10)
    
    pdf.set_font("Arial", 'B', 14)
    pdf.cell(200, 10, txt=f"Total Amount Paid: {total_price}", ln=1)
    
    return pdf.output(dest='S').encode('latin-1')

if st.button("Book Ticket", type="primary"):
    st.balloons()
    st.success("🎉 Booking Confirmed! Have a safe trip.")
    
    with st.container(border=True):
        st.markdown(f"### 🎫 Ticket Details")
        st.markdown(f"**Passenger Name:** Traveler") # Placeholder
        
        c1, c2 = st.columns(2)
        with c1:
            st.markdown("#### Outbound (HYD -> GOI)")
            st.write(f"**Date:** {dept_date.strftime('%d %b %Y')}")
            st.write(f"**Airline:** {selected_out_flight['airline']}")
            st.write(f"**Time:** {selected_out_flight['time']}")
            st.write(f"**Flight ID:** {selected_out_flight['id']}")
        
        with c2:
            st.markdown("#### Return (GOI -> HYD)")
            st.write(f"**Date:** {return_date.strftime('%d %b %Y')}")
            st.write(f"**Airline:** {selected_in_flight['airline']}")
            st.write(f"**Time:** {selected_in_flight['time']}")
            st.write(f"**Flight ID:** {selected_in_flight['id']}")
            
        st.divider()
        st.markdown(f"### Total Amount Paid: ₹{total_price}")
        
        # Generate PDF
        pdf_bytes = create_pdf("Traveler", dept_date, return_date, selected_out_flight, selected_in_flight, total_price)
        
        st.download_button(
            label="Download Ticket PDF",
            data=pdf_bytes,
            file_name="flight_ticket.pdf",
            mime="application/pdf"
        )

