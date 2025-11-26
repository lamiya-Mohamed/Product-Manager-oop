import streamlit as st


# --------------------------
#  Product Class
# --------------------------
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.available = True

    def change_price(self, new_price):
        self.price = new_price


# --------------------------
#  Team Member Class
# --------------------------
class TeamMember:
    def __init__(self, name, job):
        self.name = name
        self.job = job
        self.tasks = []

    def assign_task(self, task):
        self.tasks.append(task)


# --------------------------
#  Product Manager Class
# --------------------------
class ProductManager:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.products = []
        self.team = []

    def add_product(self, product):
        self.products.append(product)

    def assign_task_to_member(self, member, task):
        if member not in self.team:
            self.team.append(member)
        member.assign_task(task)


# --------------------------
# Streamlit App
# --------------------------
st.title("🧩 Product Manager System")

# إنشاء مدير المنتج
st.sidebar.header("👤 بيانات مدير المنتج")
pm_name = st.sidebar.text_input("اسم المدير:")
pm_age = st.sidebar.number_input("عمر المدير:", min_value=18, max_value=80, value=30)

if "pm" not in st.session_state and pm_name:
    st.session_state.pm = ProductManager(pm_name, pm_age)
    st.success("تم إنشاء مدير المنتج!")

pm = st.session_state.get("pm", None)


if pm:
    st.subheader("📦 إضافة منتج")

    # إضافة منتج
    p_name = st.text_input("اسم المنتج:")
    p_price = st.number_input("سعر المنتج:", min_value=1, value=100)

    if st.button("➕ أضف المنتج"):
        new_p = Product(p_name, p_price)
        pm.add_product(new_p)
        st.success(f"تمت إضافة المنتج: {p_name}")

    st.subheader("👥 إضافة عضو فريق")

    m_name = st.text_input("اسم العضو:")
    m_job = st.text_input("وظيفة العضو:")

    if st.button("➕ أضف العضو"):
        new_m = TeamMember(m_name, m_job)
        if "members" not in st.session_state:
            st.session_state.members = []
        st.session_state.members.append(new_m)
        st.success(f"تمت إضافة العضو: {m_name}")

    st.subheader("📝 تعيين مهمة لعضو")

    if "members" in st.session_state and st.session_state.members:
        member_list = st.session_state.members
        member_names = [m.name for m in member_list]
        selected_member_name = st.selectbox("اختر العضو:", member_names)
        task_text = st.text_input("اكتب المهمة:")

        if st.button("📌 عيّن المهمة"):
            selected_member = next(m for m in member_list if m.name == selected_member_name)
            pm.assign_task_to_member(selected_member, task_text)
            st.success(f"تم تعيين المهمة '{task_text}' إلى {selected_member.name}")

    st.divider()

    # عرض المنتجات
    st.subheader("📋 قائمة المنتجات")
    if pm.products:
        for p in pm.products:
            st.write(f"- **{p.name}** — السعر: {p.price}")
    else:
        st.write("لا يوجد منتجات مضافة.")

    # عرض الفريق
    st.subheader("👥 الفريق")
    if "members" in st.session_state and st.session_state.members:
        for m in st.session_state.members:
            st.write(f"- **{m.name}** ({m.job}) — المهام: {m.tasks}")
    else:
        st.write("لا يوجد أعضاء فريق.")
