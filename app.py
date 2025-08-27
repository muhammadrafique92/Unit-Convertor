import gradio as gr

# --- Conversion factor dictionaries (base units: meters, grams, liters) ---
length_factors_to_m = {
    "km": 1000.0,
    "m": 1.0,
    "cm": 0.01,
    "mm": 0.001,
    "mi": 1609.344,
    "yd": 0.9144,
    "ft": 0.3048,
    "in": 0.0254
}

mass_factors_to_g = {
    "kg": 1000.0,
    "g": 1.0,
    "mg": 0.001,
    "lb": 453.59237,
    "oz": 28.349523125
}

volume_factors_to_l = {
    "l": 1.0,
    "ml": 0.001,
    "m3": 1000.0,             # cubic meter
    "cup": 0.2365882365,     # US cup
    "pint": 0.473176473,     # US pint
    "gallon": 3.785411784    # US gallon
}

temperature_units = ["C", "F", "K"]

units_map = {
    "Length": list(length_factors_to_m.keys()),
    "Mass": list(mass_factors_to_g.keys()),
    "Volume": list(volume_factors_to_l.keys()),
    "Temperature": temperature_units
}

# --- Helper to format numbers nicely ---
def pretty(x):
    try:
        if abs(x) < 1e-6:
            return f"{x:.10g}"
        return ('{:.6f}'.format(x)).rstrip('0').rstrip('.')
    except:
        return str(x)

# --- Core conversion function ---
def convert(value, category, from_unit, to_unit):
    try:
        if value is None:
            return "Enter a numeric value."

        if category == "Length":
            f = length_factors_to_m
            base_val = float(value) * f[from_unit]
            result = base_val / f[to_unit]
            return f"{pretty(value)} {from_unit} = {pretty(result)} {to_unit}"

        elif category == "Mass":
            f = mass_factors_to_g
            base_val = float(value) * f[from_unit]
            result = base_val / f[to_unit]
            return f"{pretty(value)} {from_unit} = {pretty(result)} {to_unit}"

        elif category == "Volume":
            f = volume_factors_to_l
            base_val = float(value) * f[from_unit]
            result = base_val / f[to_unit]
            return f"{pretty(value)} {from_unit} = {pretty(result)} {to_unit}"

        elif category == "Temperature":
            v = float(value)
            if from_unit == "C":
                c = v
            elif from_unit == "F":
                c = (v - 32) * 5.0/9.0
            elif from_unit == "K":
                c = v - 273.15
            else:
                return "Unsupported temperature unit."

            if to_unit == "C":
                res = c
            elif to_unit == "F":
                res = (c * 9.0/5.0) + 32
            elif to_unit == "K":
                res = c + 273.15
            else:
                return "Unsupported temperature unit."

            return f"{pretty(value)} {from_unit} = {pretty(res)} {to_unit}"

        else:
            return "Unknown category."

    except Exception as e:
        return f"Error: {e}"

# --- UI: Blocks ---
def update_units(category):
    choices = units_map.get(category, [])
    from_default = choices[0] if len(choices) > 0 else None
    to_default = choices[1] if len(choices) > 1 else from_default
    return gr.update(choices=choices, value=from_default), gr.update(choices=choices, value=to_default)

def swap(from_u, to_u):
    return gr.update(value=to_u), gr.update(value=from_u)

with gr.Blocks() as demo:
    gr.Markdown("## 🔢 Simple Unit Converter (Python + Gradio)")
    with gr.Row():
        category = gr.Dropdown(list(units_map.keys()), value="Length", label="Category")
        swap_btn = gr.Button("🔁 Swap units")
    with gr.Row():
        from_unit = gr.Dropdown(units_map["Length"], label="From")
        to_unit = gr.Dropdown(units_map["Length"], label="To")
    value = gr.Number(value=1, label="Value to convert")
    convert_btn = gr.Button("Convert")
    output = gr.Textbox(label="Result", interactive=False)

    # events
    category.change(update_units, inputs=category, outputs=[from_unit, to_unit])
    swap_btn.click(swap, inputs=[from_unit, to_unit], outputs=[from_unit, to_unit])
    convert_btn.click(convert, inputs=[value, category, from_unit, to_unit], outputs=output)

# --- Run the app ---
if __name__ == "__main__":
    demo.launch()
