#!/usr/bin/env python3
"""
Simple Creative CSS Background Generator
Generates colorful gradient and pattern CSS code for beautiful backgrounds
"""

def generate_gradients():
    """Generate creative gradient backgrounds"""
    gradients = [
        {
            "name": "sunset",
            "colors": ["#FF512F", "#F09E0E", "#FFD700"]
        },
        {
            "name": "ocean",
            "colors": ["#0093E9", "#80D0C9", "#ADD8E6"]
        },
        {
            "name": "forest",
            "colors": ["#0B6623", "#2D9A50", "#7FE13D"]
        },
        {
            "name": "galaxy",
            "colors": ["#1A0033", "#660066", "#9933FF"]
        },
        {
            "name": "pastel",
            "colors": ["#FFB3E6", "#FFE6CC", "#E6F2FF"]
        }
    ]
    return gradients

def generate_css_gradient(gradient, angle=135):
    """Generate CSS gradient string"""
    color_stops = ", ".join(gradient["colors"])
    return f"linear-gradient({angle}deg, {color_stops})"

def generate_css_radial(gradient):
    """Generate CSS radial gradient"""
    color_stops = ", ".join(gradient["colors"])
    return f"radial-gradient(circle, {color_stops})"

def generate_animated_bg():
    """Generate animated background CSS"""
    css = """
/* Animated Background with Particle Effect */
@keyframes float {
    0%, 100% { transform: translateY(0px); opacity: 0.5; }
    50% { transform: translateY(-20px); opacity: 1; }
}

.particle {
    animation: float 6s infinite;
}

@keyframes gradient-shift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

.gradient-animated {
    background-size: 200% 200%;
    animation: gradient-shift 8s ease infinite;
}

@keyframes rotate {
    from { transform: rotate(0deg); }
    to { transform: rotate(360deg); }
}

.rotate-slow {
    animation: rotate 20s linear infinite;
}
"""
    return css

if __name__ == "__main__":
    print("=== Creative CSS Background Generator ===\n")
    
    gradients = generate_gradients()
    
    print("Generated Gradients:\n")
    for i, grad in enumerate(gradients, 1):
        print(f"{i}. {grad['name'].upper()}")
        print(f"   Linear: {generate_css_gradient(grad)}")
        print(f"   Radial: {generate_css_radial(grad)}")
        print()
    
    print("\nAnimated Background CSS:")
    print(generate_animated_bg())
    
    print("\nExample Usage in HTML:")
    print("background:", generate_css_gradient(gradients[0]))
    
    # Save to CSS file
    css_file = "background_styles.css"
    with open(css_file, "w") as f:
        f.write("/* Auto-generated Creative Background CSS */\n\n")
        
        # Write gradients
        f.write("/* Gradient Backgrounds */\n")
        for i, grad in enumerate(gradients, 1):
            f.write(f"\n/* {grad['name'].upper()} Gradient */\n")
            f.write(f".bg-{grad['name']} {{\n")
            f.write(f"    background: {generate_css_gradient(grad)};\n")
            f.write(f"}}\n")
            f.write(f".bg-{grad['name']}-radial {{\n")
            f.write(f"    background: {generate_css_radial(grad)};\n")
            f.write(f"}}\n")
        
        # Write animations
        f.write("\n" + generate_animated_bg())
    
    print(f"\n✓ CSS file saved as '{css_file}'")
    print(f"✓ You can now use these classes in your HTML:")
    print(f"  - .bg-sunset, .bg-ocean, .bg-forest, .bg-galaxy, .bg-pastel")
    print(f"  - Add '-radial' suffix for radial gradient versions")
    print(f"  - Use .gradient-animated class for animated backgrounds")
