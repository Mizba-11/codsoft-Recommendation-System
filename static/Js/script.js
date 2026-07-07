document.addEventListener("DOMContentLoaded", () => {

    // Fade In Animation
    const glassCard = document.querySelector(".glass-card");

    glassCard.style.opacity = "0";
    glassCard.style.transform = "translateY(30px)";

    setTimeout(() => {
        glassCard.style.transition = "all 0.8s ease";
        glassCard.style.opacity = "1";
        glassCard.style.transform = "translateY(0)";
    }, 200);

    // Button Loading Effect
    const form = document.querySelector("form");
    const button = document.querySelector("button");

    if (form) {
        form.addEventListener("submit", () => {

            button.innerHTML =
                '<i class="fa-solid fa-spinner fa-spin"></i> Loading...';

            button.disabled = true;
        });
    }

    // Smooth Scroll to Results
    const results = document.querySelector(".results");

    if (results) {
        setTimeout(() => {
            results.scrollIntoView({
                behavior: "smooth",
                block: "start"
            });
        }, 300);
    }

    // Card Hover Animation
    const cards = document.querySelectorAll(".card");

    cards.forEach(card => {

        card.addEventListener("mouseenter", () => {
            card.style.transform = "translateY(-8px) scale(1.02)";
        });

        card.addEventListener("mouseleave", () => {
            card.style.transform = "translateY(0) scale(1)";
        });

    });

});