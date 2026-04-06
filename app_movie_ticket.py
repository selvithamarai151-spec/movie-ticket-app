import streamlit as st

st.title("🎬 Movie Ticket Booking System")

customer_name = st.text_input("Customer Name")

movie_title = st.selectbox(
    "Movie Title",
    ["Avengers", "Kung Fu Panda", "Frozen"]
)

show_time = st.selectbox(
    "Show Time",
    ["10:00 AM", "2:00 PM", "8:00 PM"]
)

seat_type = st.radio(
    "Seat Type",
    ["Standard", "Premium"]
)

if st.button("Book Ticket"):
    try:
        if customer_name.strip() == "":
            raise ValueError("Customer name cannot be empty.")

        st.success("🎉 Ticket Booked Successfully!")

        st.write("Booking Details")
        st.write("Customer Name:", customer_name)
        st.write("Movie Title:", movie_title)
        st.write("Show Time:", show_time)
        st.write("Seat Type:", seat_type)

    except ValueError as ve:
        st.error(f"Error: {ve}")

    except Exception as e:
        st.error(f"Unexpected Error: {e}")