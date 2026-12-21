
// =====================================
// TASKBRIDGE - Main JavaScript
// =====================================

document.addEventListener("DOMContentLoaded", () => {

    // Mobile Navigation
    const menuButton = document.querySelector(".menu-toggle");
    const navMenu = document.querySelector(".nav-links");

    if (menuButton && navMenu) {
        menuButton.addEventListener("click", () => {
            navMenu.classList.toggle("active");
        });
    }

    // Close mobile menu after clicking a link
    document.querySelectorAll(".nav-links a").forEach(link => {
        link.addEventListener("click", () => {
            if (navMenu) {
                navMenu.classList.remove("active");
            }
        });
    });

    // Smooth scrolling
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener("click", function (event) {
            const target = document.querySelector(
                this.getAttribute("href")
            );

            if (target) {
                event.preventDefault();
                target.scrollIntoView({
                    behavior: "smooth"
                });
            }
        });
    });

    // Contact Form
    const contactForm = document.querySelector("#contact-form");

    if (contactForm) {
        contactForm.addEventListener("submit", function (event) {
            event.preventDefault();

            const name = document.querySelector("#name")?.value.trim();
            const email = document.querySelector("#email")?.value.trim();
            const message = document.querySelector("#message")?.value.trim();

            if (!name || !email || !message) {
                alert("Please complete all fields.");
                return;
            }

            const subject = encodeURIComponent(
                "TASKBRIDGE Customer Enquiry"
            );

            const body = encodeURIComponent(
                `Name: ${name}\nEmail: ${email}\n\nMessage:\n${message}`
            );

            window.location.href =
                `mailto:mungaithomas397@gmail.com?subject=${subject}&body=${body}`;
        });
    }

    // Footer year
    const year = document.querySelector("#year");

    if (year) {
        year.textContent = new Date().getFullYear();
    }

});


// =====================================
// NOVA AI CHAT CONNECTION
// =====================================

document.addEventListener("DOMContentLoaded", () => {
    const chatForm = document.querySelector("#nova-chat-form");
    const chatInput = document.querySelector("#nova-input");
    const chatMessages = document.querySelector("#chat-messages");
    const sendButton = document.querySelector("#nova-send");

    let conversationId = null;

    const NOVA_API_URL =
        "https://crispy-fishstick-6vxg955p4rpvcr5qj-8002.app.github.dev";

    if (!chatForm || !chatInput || !chatMessages || !sendButton) {
        return;
    }

    function addMessage(message, sender) {
        const element = document.createElement("div");

        element.classList.add(
            "chat-message",
            sender === "user" ? "user-message" : "nova-message"
        );

        element.textContent = message;
        chatMessages.appendChild(element);
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    chatForm.addEventListener("submit", async (event) => {
        event.preventDefault();

        const message = chatInput.value.trim();
        if (!message) return;

        addMessage(message, "user");
        chatInput.value = "";
        sendButton.disabled = true;
        sendButton.textContent = "Sending...";

        try {
            const response = await fetch(`${NOVA_API_URL}/chat`, {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({ message, conversation_id: conversationId })
            });

            if (!response.ok) {
                throw new Error(`API error: ${response.status}`);
            }

            const data = await response.json();
            conversationId = data.conversation_id;
            addMessage(data.response, "nova");

        } catch (error) {
            console.error("NOVA connection error:", error);
            addMessage(
                "I cannot connect to NOVA right now. Please try again.",
                "nova"
            );
        } finally {
            sendButton.disabled = false;
            sendButton.textContent = "Send";
            chatInput.focus();
        }
    });
});
