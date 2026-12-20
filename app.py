
import streamlit as st
import pandas as pd
import plotly.express as px
import database
import ai_assistant


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Inventory Management",
    page_icon="📦",
    layout="wide"
)

database.create_table()


# ==========================================
# CUSTOM STYLING
# ==========================================

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# DATABASE FUNCTIONS
# ==========================================

def load_data():

    records = database.get_all_products()

    return pd.DataFrame(
        records,
        columns=[
            "ID", "Product", "Quantity",
            "Price", "Minimum Stock"
        ]
    )


def load_transactions():

    records = database.get_stock_transactions()

    return pd.DataFrame(
        records,
        columns=[
            "Product", "Transaction",
            "Quantity", "Date"
        ]
    )


# ==========================================
# APPLICATION HEADER
# ==========================================

st.title("📦 AI Inventory Management Assistant")

st.caption(
    "Smart Warehouse Management | Python | SQLite | Streamlit | OpenAI"
)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("📦 Inventory System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "AI Assistant",
        "Manage Products",
        "Receive Stock",
        "Dispatch Stock",
        "Low Stock Report",
        "Transaction History"
    ]
)

df = load_data()


# ==========================================
# 1. DASHBOARD
# ==========================================

if page == "Dashboard":

    st.header("📊 Inventory Overview")

    total_products = len(df)

    total_quantity = (
        int(df["Quantity"].sum())
        if not df.empty else 0
    )

    total_value = (
        (df["Quantity"] * df["Price"]).sum()
        if not df.empty else 0
    )

    low_stock_count = (
        (df["Quantity"] < df["Minimum Stock"]).sum()
        if not df.empty else 0
    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Products", total_products)

    col2.metric("Total Stock", total_quantity)

    col3.metric(
        "Inventory Value",
        f"₹{total_value:,.2f}"
    )

    col4.metric("Low Stock Items", int(low_stock_count))

    st.divider()

    if not df.empty:

        left, right = st.columns(2)

        with left:

            st.subheader("Product Stock Levels")

            fig = px.bar(
                df,
                x="Product",
                y="Quantity",
                color="Product",
                title="Available Stock by Product"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        with right:

            st.subheader("Inventory Distribution")

            fig = px.pie(
                df,
                names="Product",
                values="Quantity",
                hole=0.4
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        st.subheader("Current Inventory")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No products available.")


# ==========================================
# 2. AI INVENTORY ASSISTANT
# ==========================================

elif page == "AI Assistant":

    st.header("🤖 AI Inventory Assistant")

    st.write(
        "Ask questions about your warehouse inventory "
        "using natural language."
    )

    st.caption(
        "Example: Which products are running low?"
    )

    if "ai_chat_history" not in st.session_state:

        st.session_state.ai_chat_history = []

    # Clear conversation
    if st.button("Clear Conversation"):

        st.session_state.ai_chat_history = []
        st.rerun()

    # Display previous messages
    for message in st.session_state.ai_chat_history:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    # Chat input
    question = st.chat_input(
        "Ask something about your inventory..."
    )

    if question:

        st.session_state.ai_chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):

            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("AI is analysing your inventory..."):

                inventory_records = database.get_all_products()

                transaction_records = (
                    database.get_stock_transactions()
                )

                answer = ai_assistant.ask_inventory_ai(
                    question,
                    inventory_records,
                    transaction_records
                )

            st.markdown(answer)

        st.session_state.ai_chat_history.append({
            "role": "assistant",
            "content": answer
        })


# ==========================================
# 3. MANAGE PRODUCTS
# ==========================================

elif page == "Manage Products":

    st.header("➕ Manage Products")

    with st.form("add_product_form"):

        name = st.text_input("Product Name")

        quantity = st.number_input(
            "Initial Quantity",
            min_value=0,
            step=1
        )

        price = st.number_input(
            "Product Price",
            min_value=0.0,
            step=10.0
        )

        minimum_stock = st.number_input(
            "Minimum Stock Level",
            min_value=0,
            step=1
        )

        submitted = st.form_submit_button("Add Product")

        if submitted:

            name = name.strip()

            if not name:

                st.error("Enter a product name.")

            elif any(
                p.lower() == name.lower()
                for p in df["Product"].tolist()
            ):

                st.error("Product already exists.")

            else:

                saved = database.add_product_db(
                    name,
                    int(quantity),
                    float(price),
                    int(minimum_stock)
                )

                if saved:

                    if quantity > 0:

                        database.add_stock_transaction(
                            name,
                            "Initial Stock",
                            int(quantity)
                        )

                    st.success("Product added successfully!")

                    st.rerun()

                else:

                    st.error("Unable to add product.")

    st.subheader("Existing Products")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )


# ==========================================
# 4. RECEIVE STOCK
# ==========================================

elif page == "Receive Stock":

    st.header("📥 Receive Stock")

    if df.empty:

        st.info("No products available.")

    else:

        product_names = df["Product"].tolist()

        with st.form("receive_form"):

            selected = st.selectbox(
                "Select Product",
                product_names
            )

            quantity = st.number_input(
                "Received Quantity",
                min_value=1,
                step=1
            )

            submitted = st.form_submit_button("Receive Stock")

            if submitted:

                product = df[
                    df["Product"] == selected
                ].iloc[0]

                new_quantity = (
                    int(product["Quantity"]) + int(quantity)
                )

                updated = database.update_product_stock(
                    selected,
                    new_quantity
                )

                if updated:

                    database.add_stock_transaction(
                        selected,
                        "Received",
                        int(quantity)
                    )

                    st.success(
                        f"{quantity} units received. "
                        f"New stock: {new_quantity}"
                    )

                    st.rerun()

                else:

                    st.error("Stock update failed.")


# ==========================================
# 5. DISPATCH STOCK
# ==========================================

elif page == "Dispatch Stock":

    st.header("📤 Dispatch Stock")

    if df.empty:

        st.info("No products available.")

    else:

        product_names = df["Product"].tolist()

        with st.form("dispatch_form"):

            selected = st.selectbox(
                "Select Product",
                product_names
            )

            quantity = st.number_input(
                "Dispatch Quantity",
                min_value=1,
                step=1
            )

            submitted = st.form_submit_button("Dispatch Stock")

            if submitted:

                product = df[
                    df["Product"] == selected
                ].iloc[0]

                available = int(product["Quantity"])

                if quantity > available:

                    st.error("Insufficient stock!")

                else:

                    new_quantity = (
                        available - int(quantity)
                    )

                    updated = database.update_product_stock(
                        selected,
                        new_quantity
                    )

                    if updated:

                        database.add_stock_transaction(
                            selected,
                            "Dispatched",
                            int(quantity)
                        )

                        st.success(
                            f"{quantity} units dispatched. "
                            f"Remaining: {new_quantity}"
                        )

                        st.rerun()

                    else:

                        st.error("Stock update failed.")


# ==========================================
# 6. LOW STOCK REPORT
# ==========================================

elif page == "Low Stock Report":

    st.header("⚠️ Low Stock Report")

    if not df.empty:

        low_stock = df[
            df["Quantity"] < df["Minimum Stock"]
        ]

        if low_stock.empty:

            st.success(
                "All products have sufficient stock!"
            )

        else:

            st.warning(
                f"{len(low_stock)} products need restocking."
            )

            st.dataframe(
                low_stock,
                use_container_width=True,
                hide_index=True
            )

    else:

        st.info("No products available.")


# ==========================================
# 7. TRANSACTION HISTORY
# ==========================================

elif page == "Transaction History":

    st.header("📋 Stock Transaction History")

    transactions = load_transactions()

    if transactions.empty:

        st.info("No transactions recorded yet.")

    else:

        st.dataframe(
            transactions,
            use_container_width=True,
            hide_index=True
        )

        fig = px.bar(
            transactions,
            x="Product",
            y="Quantity",
            color="Transaction",
            title="Stock Movement History"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ==========================================
# SIDEBAR FOOTER
# ==========================================

st.sidebar.divider()

st.sidebar.caption(
    "AI Inventory Management Assistant"
)

st.sidebar.caption(
    "Powered by Python, SQLite, Streamlit & OpenAI"
)
