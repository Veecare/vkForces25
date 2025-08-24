# app.py

import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# ----------------------
# Utility: Draw Force Diagram
# ----------------------
def draw_force_diagram(net_force, applied_force, friction_force, title):
    fig, ax = plt.subplots(figsize=(8, 5))  # bigger figure
    
    ax.set_xlim(-12, 12)
    ax.set_ylim(-2, 3)
    ax.set_aspect('equal', adjustable='box')
    ax.axis('off')

    # Object (block)
    ax.add_patch(plt.Rectangle((-2.5, -0.5), 5, 1, fc="lightgray", ec="black"))

    # Ground line
    ax.hlines(y=-0.5, xmin=-12, xmax=12, color="brown", linewidth=2)

    # Applied force
    if applied_force != 0:
        ax.annotate(f"{applied_force} N",
                    xy=(2.5, 0), xytext=(6, 1.5), fontsize=12,
                    arrowprops=dict(facecolor="green", arrowstyle="->", lw=2),
                    color="green", ha="center")

    # Friction force
    if friction_force > 0:
        ax.annotate(f"{friction_force} N",
                    xy=(-2.5, 0), xytext=(-7, 1.5), fontsize=12,
                    arrowprops=dict(facecolor="red", arrowstyle="->", lw=2),
                    color="red", ha="center")

    # Net force
    if net_force != 0:
        ax.annotate(f"Net Force = {net_force} N",
                    xy=(0, 0.5), xytext=(0, 2.2), fontsize=14,
                    arrowprops=dict(facecolor="blue", arrowstyle="->", lw=2),
                    color="blue", ha="center")
    else:
        ax.text(0, 2.2, "Net Force = 0 N", ha="center", fontsize=14, color="blue")

    ax.set_title(title, fontsize=16, pad=20)
    st.pyplot(fig)

# ----------------------
# Newton’s Laws Content
# ----------------------

def law_one():
    st.header("Newton’s First Law of Motion – Inertia")

    st.markdown("""
    - An object at rest stays at rest, and an object in motion continues in a straight line at constant velocity,  
      **unless acted upon by a net external force**.
    - This resistance to changes in motion is called **inertia**.
    """)

    col1, col2 = st.columns(2)
    with col1:
        draw_force_diagram(net_force=0, applied_force=10, friction_force=0,
                           title="Inertia: Nearly Frictionless")
        st.caption("No friction → motion persists at constant velocity.")

    with col2:
        draw_force_diagram(net_force=-5, applied_force=10, friction_force=15,
                           title="Inertia with Friction")
        st.caption("Friction opposes → velocity decreases.")

    # Simulation graph
    st.subheader("Simulation: Motion with and without friction")
    t = np.linspace(0, 10, 100)
    v_no_friction = np.ones_like(t) * 5
    v_with_friction = np.maximum(5 - 0.5*t, 0)

    fig, ax = plt.subplots(figsize=(8,5))
    ax.plot(t, v_no_friction, label="No friction", lw=2)
    ax.plot(t, v_with_friction, label="With friction", lw=2)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Velocity (m/s)")
    ax.set_title("Velocity vs Time")
    ax.legend()
    st.pyplot(fig)

def law_two():
    st.header("Newton’s Second Law of Motion – F = ma")

    st.markdown("""
    - The acceleration **a** of an object is directly proportional to the **net force F** acting on it,  
      and inversely proportional to its **mass m**.
    - Mathematically: $F = ma$
    """)

    draw_force_diagram(net_force=24, applied_force=24, friction_force=0,
                       title="Example: 6 kg object, a = 4 m/s²")

    # Simulation graph
    st.subheader("Simulation: Effect of mass on acceleration")
    F = 20
    masses = [2, 4, 8]
    t = np.linspace(0, 5, 100)

    fig, ax = plt.subplots(figsize=(8,5))
    for m in masses:
        a = F / m
        v = a * t
        ax.plot(t, v, label=f"m = {m} kg (a={a:.2f} m/s²)")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Velocity (m/s)")
    ax.set_title("Velocity vs Time for different masses under same force")
    ax.legend()
    st.pyplot(fig)

def law_three():
    st.header("Newton’s Third Law of Motion – Action-Reaction")

    st.markdown("""
    - For every action, there is an **equal and opposite reaction**.  
    - Forces always come in pairs acting on **different bodies**.
    """)

    # Rocket example
    fig, ax = plt.subplots(figsize=(6,6))
    ax.set_xlim(-2,2)
    ax.set_ylim(-2,6)
    ax.axis("off")
    ax.add_patch(plt.Rectangle((-0.5,0),1,2,fc="gray",ec="black"))
    ax.annotate("Action: gas down", xy=(0,0), xytext=(0,-1.5),
                arrowprops=dict(facecolor="red", arrowstyle="->", lw=2),
                ha="center", fontsize=12, color="red")
    ax.annotate("Reaction: rocket up", xy=(0,2), xytext=(0,4.5),
                arrowprops=dict(facecolor="green", arrowstyle="->", lw=2),
                ha="center", fontsize=12, color="green")
    st.pyplot(fig)

    # Simulation: Two skaters push apart
    st.subheader("Simulation: Action-Reaction in motion")
    m1, m2 = 50, 70
    F = 100
    t = np.linspace(0, 5, 100)
    v1 = (F/m1) * t
    v2 = (F/m2) * t

    fig, ax = plt.subplots(figsize=(8,5))
    ax.plot(t, v1, label="Skater A (50 kg)")
    ax.plot(t, v2, label="Skater B (70 kg)")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Velocity (m/s)")
    ax.set_title("Equal and opposite forces → different accelerations")
    ax.legend()
    st.pyplot(fig)

# ----------------------
# Assessment
# ----------------------

def assessment():
    st.header("Assessment – Newton’s Laws of Motion")

    # Multiple Choice Questions
    st.subheader("Multiple Choice Questions (5 per law)")

    mcq = {
        "Q1": {"q": "Which of the following best illustrates Newton’s First Law?",
               "options": ["A ball rolling stops because of inertia.",
                           "A spacecraft moves at constant speed in deep space.",
                           "A heavier object falls faster than a lighter one.",
                           "Force equals mass times acceleration."],
               "ans": 1},
        "Q2": {"q": "If net force = 0, the object:",
               "options": ["Accelerates", "Moves with constant velocity", "Stops immediately", "Moves in a circle"],
               "ans": 1},
        # ... (expand with more Qs per law)
    }

    for k,v in mcq.items():
        st.markdown(f"**{k}: {v['q']}**")
        choice = st.radio("Choose one:", v["options"], key=k)
        if choice == v["options"][v["ans"]]:
            st.success("✅ Correct!")
        else:
            st.error("❌ Try again.")

    # Conceptual Qs
    st.subheader("Conceptual Questions (5 per law)")
    st.markdown("""
    1. Explain why passengers lurch forward in a bus when it suddenly stops.  
    2. A cart of 10 kg is pulled with a force of 40 N. Find its acceleration.  
    3. Why does a rocket move upwards when exhaust gases move downwards?  
    4. Why is it easier to push an empty trolley than a full one?  
    5. Two ice skaters push each other apart. Explain what happens and why.
    """)

    st.text_area("Write your answers here:")

    with st.expander("📖 Mark Scheme"):
        st.markdown("""
        - **Q1:** Inertia keeps motion unchanged without net force.  
        - **Q2:** $a = F/m$ → acceleration.  
        - **Q3:** Newton’s 3rd Law, equal and opposite forces.  
        - **Q4:** Greater mass → lower acceleration for same force.  
        - **Q5:** Equal and opposite momenta, lighter skater accelerates more.
        """)

# ----------------------
# Main App
# ----------------------
def main():
    st.title("Newton’s Laws of Motion – Interactive Learning")

    tabs = st.tabs(["First Law", "Second Law", "Third Law", "Assessment"])
    with tabs[0]: law_one()
    with tabs[1]: law_two()
    with tabs[2]: law_three()
    with tabs[3]: assessment()

if __name__ == "__main__":
    main()
