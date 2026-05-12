import reflex as rx

# ═══════════════════════════════════════
#  COLORES
# ═══════════════════════════════════════
TEAL       = "#0D9488"
TEAL_LIGHT = "#CCFBF1"
TEAL_DARK  = "#0F766E"
DARK       = "#0F172A"
GRAY       = "#64748B"
GRAY_LIGHT = "#F1F5F9"
WHITE      = "#FFFFFF"
FONT_BODY    = "'DM Sans', sans-serif"
FONT_DISPLAY = "'Sora', sans-serif"


# ═══════════════════════════════════════
#  STATE (para el menú móvil y el form)
# ═══════════════════════════════════════
class State(rx.State):
    email: str = ""
    submitted: bool = False
    menu_open: bool = False

    def set_email(self, value: str):
        self.email = value

    def submit_email(self):
        if self.email:
            self.submitted = True

    def toggle_menu(self):
        self.menu_open = not self.menu_open


# ═══════════════════════════════════════
#  BOTONES REUTILIZABLES
# ═══════════════════════════════════════
def btn_primary(label: str, on_click=None) -> rx.Component:
    return rx.button(
        label,
        background_color=TEAL,
        color=WHITE,
        border_radius="8px",
        padding="0.55rem 1.3rem",
        font_size="0.9rem",
        font_weight="600",
        cursor="pointer",
        border="none",
        font_family=FONT_BODY,
        on_click=on_click,
        _hover={
            "background_color": TEAL_DARK,
            "transform": "translateY(-1px)",
            "box_shadow": "0 6px 20px rgba(13,148,136,0.4)",
        },
        transition="all 0.2s ease",
    )


def btn_outline(label: str) -> rx.Component:
    return rx.button(
        label,
        background_color="transparent",
        color=DARK,
        border="1.5px solid #CBD5E1",
        border_radius="8px",
        padding="0.5rem 1.2rem",
        font_size="0.9rem",
        font_weight="500",
        cursor="pointer",
        font_family=FONT_BODY,
        _hover={"border_color": TEAL, "color": TEAL},
        transition="all 0.2s ease",
    )


# ═══════════════════════════════════════
#  NAVBAR
# ═══════════════════════════════════════
def navbar() -> rx.Component:
    return rx.box(
        rx.hstack(
            # ── Logo
            rx.hstack(
                rx.box(
                    rx.text("F", color=WHITE, font_weight="700", font_size="1rem"),
                    background_color=TEAL,
                    border_radius="8px",
                    width="32px",
                    height="32px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                rx.text(
                    "Finpay",
                    font_family=FONT_DISPLAY,
                    font_size="1.25rem",
                    font_weight="700",
                    color=DARK,
                ),
                spacing="2",
                align="center",
            ),
            # ── Links (ocultos en móvil)
            rx.hstack(
                rx.link("Products", href="#features", color=GRAY, font_size="0.9rem",
                        font_weight="500", text_decoration="none",
                        _hover={"color": DARK}, font_family=FONT_BODY),
                rx.link("Customers", href="#stats", color=GRAY, font_size="0.9rem",
                        font_weight="500", text_decoration="none",
                        _hover={"color": DARK}, font_family=FONT_BODY),
                rx.link("Pricing", href="#pricing", color=GRAY, font_size="0.9rem",
                        font_weight="500", text_decoration="none",
                        _hover={"color": DARK}, font_family=FONT_BODY),
                rx.link("Learn", href="#footer", color=GRAY, font_size="0.9rem",
                        font_weight="500", text_decoration="none",
                        _hover={"color": DARK}, font_family=FONT_BODY),
                spacing="6",
                display=["none", "none", "flex", "flex"],
            ),
            # ── Botones auth
            rx.hstack(
                btn_outline("Login"),
                btn_primary("Sign Up"),
                spacing="3",
            ),
            justify="between",
            align="center",
            width="100%",
        ),
        background_color=WHITE,
        padding="1rem 4rem",
        border_bottom="1px solid #E2E8F0",
        position="sticky",
        top="0",
        z_index="100",
        box_shadow="0 1px 4px rgba(0,0,0,0.05)",
        font_family=FONT_BODY,
        width="100%",
    )


# ═══════════════════════════════════════
#  TARJETA DE PAGO (hero derecha)
# ═══════════════════════════════════════
def pay_card() -> rx.Component:
    return rx.box(
        rx.vstack(
            # Cabecera de la tarjeta
            rx.hstack(
                rx.vstack(
                    rx.text("Balance", color=GRAY, font_size="0.75rem",
                            font_family=FONT_BODY),
                    rx.text("$24,500.00", font_size="1.5rem", font_weight="700",
                            color=DARK, font_family=FONT_DISPLAY),
                    spacing="1",
                    align="start",
                ),
                rx.box(
                    rx.text("↑", color=TEAL, font_size="1.2rem", font_weight="700"),
                    background_color=TEAL_LIGHT,
                    border_radius="50%",
                    width="38px",
                    height="38px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                justify="between",
                align="center",
                width="100%",
            ),
            # Pequeña barra de progreso decorativa
            rx.box(
                rx.box(
                    background_color=TEAL,
                    height="100%",
                    width="65%",
                    border_radius="4px",
                ),
                background_color="#E2E8F0",
                border_radius="4px",
                height="6px",
                width="100%",
                margin_y="0.5rem",
            ),
            rx.hstack(
                rx.text("Monthly limit", color=GRAY, font_size="0.72rem",
                        font_family=FONT_BODY),
                rx.text("65%", color=TEAL, font_size="0.72rem", font_weight="600",
                        font_family=FONT_BODY),
                justify="between",
                width="100%",
            ),
            # Botón Pay
            rx.button(
                "Pay  →",
                background_color=TEAL,
                color=WHITE,
                width="100%",
                border_radius="8px",
                padding="0.75rem",
                font_weight="600",
                font_size="0.95rem",
                border="none",
                cursor="pointer",
                font_family=FONT_BODY,
                margin_top="0.5rem",
                _hover={"background_color": TEAL_DARK},
                transition="background-color 0.2s",
            ),
            spacing="2",
            width="100%",
        ),
        background_color=WHITE,
        border_radius="18px",
        padding="1.6rem",
        box_shadow="0 24px 64px rgba(0,0,0,0.13)",
        width="250px",
        font_family=FONT_BODY,
        # Animación float via CSS
        style={
            "animation": "float 4s ease-in-out infinite",
            "@keyframes float": {
                "0%, 100%": {"transform": "translateY(0px)"},
                "50%": {"transform": "translateY(-12px)"},
            },
        },
    )


# ═══════════════════════════════════════
#  HERO
# ═══════════════════════════════════════
def hero() -> rx.Component:
    return rx.box(
        rx.hstack(
            # ── Columna izquierda
            rx.vstack(
                # Badge
                rx.box(
                    rx.text(
                        "✦  Financial OS for Modern Business",
                        color=TEAL,
                        font_size="0.78rem",
                        font_weight="700",
                        letter_spacing="0.06em",
                        font_family=FONT_BODY,
                    ),
                    background_color=TEAL_LIGHT,
                    border_radius="999px",
                    padding="0.3rem 1rem",
                    display="inline-block",
                ),
                # Headline
                rx.text(
                    "Streamline payments, grow faster.",
                    font_family=FONT_DISPLAY,
                    font_size=["2rem", "2.6rem", "3.2rem", "3.5rem"],
                    font_weight="700",
                    color=DARK,
                    line_height="1.15",
                    max_width="500px",
                ),
                # Subtítulo
                rx.text(
                    "Design a financial operating system that works for "
                    "your business and enables streamlined cash flow "
                    "management — all in one place.",
                    color=GRAY,
                    font_size="1rem",
                    max_width="440px",
                    line_height="1.75",
                    font_family=FONT_BODY,
                ),
                # Input + botón CTA — INTERACTIVO
                rx.cond(
                    State.submitted,
                    # Si ya envió el email
                    rx.box(
                        rx.text(
                            "🎉  ¡Gracias! Te contactaremos pronto.",
                            color=TEAL,
                            font_weight="600",
                            font_family=FONT_BODY,
                        ),
                        background_color=TEAL_LIGHT,
                        border_radius="8px",
                        padding="0.8rem 1.2rem",
                    ),
                    # Formulario normal
                    rx.hstack(
                        rx.input(
                            placeholder="Your business email",
                            value=State.email,
                            on_change=State.set_email,
                            background_color=WHITE,
                            border="1.5px solid #E2E8F0",
                            border_radius="8px",
                            padding="0.65rem 1rem",
                            font_size="0.9rem",
                            width="260px",
                            font_family=FONT_BODY,
                            _focus={"border_color": TEAL, "outline": "none"},
                            _placeholder={"color": "#94A3B8"},
                        ),
                        btn_primary("Get Started ↗", on_click=State.submit_email),
                        spacing="2",
                        flex_wrap="wrap",
                    ),
                ),
                # Logos partners
                rx.vstack(
                    rx.text("Trusted by leading companies",
                            color=GRAY, font_size="0.78rem", font_family=FONT_BODY),
                    rx.hstack(
                        rx.text("Klarna.", font_weight="700", color=DARK,
                                font_size="1rem", font_family=FONT_BODY),
                        rx.text("coinbase", font_weight="600", color="#1E3A5F",
                                font_size="1rem", font_family=FONT_BODY),
                        rx.text("✦ instacart", font_weight="600", color="#43A047",
                                font_size="1rem", font_family=FONT_BODY),
                        spacing="5",
                        flex_wrap="wrap",
                    ),
                    spacing="2",
                    align="start",
                ),
                spacing="5",
                align="start",
                flex="1",
            ),

            # ── Columna derecha (tarjeta)
            rx.box(
                # Blob decorativo
                rx.box(
                    position="absolute",
                    top="0",
                    right="0",
                    width="300px",
                    height="300px",
                    background_color=TEAL_LIGHT,
                    border_radius="50% 40% 60% 45%",
                    opacity="0.55",
                    z_index="1",
                ),
                # Tarjeta encima del blob
                rx.box(
                    pay_card(),
                    position="relative",
                    z_index="2",
                ),
                position="relative",
                display=["none", "none", "block", "block"],
                min_width="300px",
                height="300px",
                align_items="center",
                justify_content="center",
            ),

            justify="between",
            align="center",
            spacing="8",
            flex_wrap="wrap",
            width="100%",
        ),
        background_color=GRAY_LIGHT,
        padding=["2.5rem 1.5rem", "3rem 2.5rem", "5rem 4rem", "5rem 6rem"],
        overflow="hidden",
        font_family=FONT_BODY,
        id="hero",
    )


# ═══════════════════════════════════════
#  FEATURE CARD
# ═══════════════════════════════════════
def feature_card(
    icon: str,
    title: str,
    desc: str,
    active: bool = False,
) -> rx.Component:
    return rx.vstack(
        rx.box(
            rx.text(icon, font_size="1.4rem"),
            background_color=TEAL_LIGHT if active else GRAY_LIGHT,
            border_radius="10px",
            width="50px",
            height="50px",
            display="flex",
            align_items="center",
            justify_content="center",
        ),
        rx.text(title, font_weight="600", font_size="1rem", color=DARK,
                font_family=FONT_BODY),
        rx.text(desc, color=GRAY, font_size="0.875rem", line_height="1.65",
                font_family=FONT_BODY),
        spacing="3",
        align="start",
        background_color=WHITE,
        border_radius="16px",
        padding="1.8rem",
        border=f"1.5px solid {'#0D9488' if active else '#E2E8F0'}",
        box_shadow="0 4px 20px rgba(13,148,136,0.08)" if active else "none",
        _hover={
            "border_color": TEAL,
            "box_shadow": "0 8px 30px rgba(13,148,136,0.12)",
            "transform": "translateY(-3px)",
        },
        transition="all 0.25s ease",
        flex="1",
        min_width="210px",
        cursor="default",
    )


# ═══════════════════════════════════════
#  SECCIÓN FEATURES
# ═══════════════════════════════════════
def features() -> rx.Component:
    return rx.box(
        # Cabecera
        rx.vstack(
            rx.text(
                "FUTURE PAYMENT",
                color=TEAL,
                font_size="0.78rem",
                font_weight="700",
                letter_spacing="0.12em",
                font_family=FONT_BODY,
            ),
            rx.text(
                "Experience that grows with your scale.",
                font_family=FONT_DISPLAY,
                font_size=["1.8rem", "2.2rem", "2.6rem"],
                font_weight="700",
                color=DARK,
                max_width="480px",
                line_height="1.2",
            ),
            rx.text(
                "Design a financial operating system that works for your "
                "business and streamlined cash flow management.",
                color=GRAY,
                max_width="440px",
                line_height="1.7",
                font_size="0.95rem",
                font_family=FONT_BODY,
            ),
            spacing="4",
            align="start",
            margin_bottom="2.5rem",
        ),
        # Grid de tarjetas
        rx.flex(
            feature_card(
                "⇄",
                "Free transfers",
                "Create a financial experience easy and automate repeat "
                "purchases by scheduling recurring payments.",
                active=True,
            ),
            feature_card(
                "🏛",
                "Multiple account",
                "Run your operations with cash from your account and optimize "
                "costs with direct bank transfers.",
            ),
            feature_card(
                "🔒",
                "Secure payments",
                "Enterprise-grade encryption and fraud detection keep every "
                "transaction safe and protected 24/7.",
            ),
            feature_card(
                "📊",
                "Real-time analytics",
                "Get instant visibility into your cash flow with dashboards "
                "that update in real time.",
            ),
            gap="1.5rem",
            flex_wrap="wrap",
            width="100%",
        ),
        padding=["2.5rem 1.5rem", "3rem 2.5rem", "5rem 4rem", "5rem 6rem"],
        background_color=WHITE,
        font_family=FONT_BODY,
        id="features",
        width="100%",
    )


# ═══════════════════════════════════════
#  STATS BANNER
# ═══════════════════════════════════════
def stat_item(value: str, label: str) -> rx.Component:
    return rx.vstack(
        rx.text(value, font_size=["1.8rem", "2.2rem", "2.6rem"],
                font_weight="700", color=WHITE, font_family=FONT_DISPLAY),
        rx.text(label, color=TEAL_LIGHT, font_size="0.875rem",
                font_family=FONT_BODY, text_align="center"),
        spacing="1",
        align="center",
    )


def stats_banner() -> rx.Component:
    return rx.flex(
        stat_item("$2.4B+", "Total payments processed"),
        stat_item("98%",    "Uptime guarantee"),
        stat_item("150+",   "Countries supported"),
        stat_item("10k+",   "Businesses trust us"),
        justify="between",
        flex_wrap="wrap",
        gap="2.5rem",
        background_color=DARK,
        padding=["2.5rem 1.5rem", "3rem 2.5rem", "4rem 6rem"],
        width="100%",
        id="stats",
    )


# ═══════════════════════════════════════
#  PRICING CARD
# ═══════════════════════════════════════
def pricing_card(
    plan: str,
    price: str,
    desc: str,
    features: list,
    highlighted: bool = False,
) -> rx.Component:
    bg    = TEAL        if highlighted else WHITE
    tc    = WHITE       if highlighted else DARK
    sc    = TEAL_LIGHT  if highlighted else GRAY
    check = TEAL_LIGHT  if highlighted else TEAL
    bdr   = "none"      if highlighted else f"2px solid {TEAL}"
    shd   = "0 20px 60px rgba(13,148,136,0.28)" if highlighted else "none"

    return rx.vstack(
        rx.hstack(
            rx.vstack(
                rx.text(plan, font_weight="700", font_size="1.1rem", color=tc,
                        font_family=FONT_BODY),
                rx.text(desc, font_size="0.8rem", color=sc, font_family=FONT_BODY),
                spacing="1",
                align="start",
            ),
            rx.text(
                price,
                font_size="2rem",
                font_weight="800",
                font_family=FONT_DISPLAY,
                color=WHITE if highlighted else TEAL,
            ),
            justify="between",
            align="start",
            width="100%",
        ),
        rx.divider(
            border_color="rgba(255,255,255,0.2)" if highlighted else "#E2E8F0",
            margin_y="0.4rem",
        ),
        *[
            rx.hstack(
                rx.text("✓", color=check, font_weight="700", font_size="0.9rem"),
                rx.text(f, font_size="0.875rem", color=sc, font_family=FONT_BODY),
                spacing="2",
            )
            for f in features
        ],
        rx.spacer(),
        rx.button(
            "Get started →",
            background_color=WHITE if highlighted else TEAL,
            color=TEAL if highlighted else WHITE,
            border_radius="8px",
            padding="0.65rem 0",
            width="100%",
            font_weight="600",
            font_size="0.9rem",
            cursor="pointer",
            border="none",
            font_family=FONT_BODY,
            _hover={"opacity": "0.88"},
            transition="opacity 0.2s",
            margin_top="1rem",
        ),
        spacing="3",
        align="start",
        background_color=bg,
        border_radius="18px",
        padding="2rem",
        border=bdr,
        box_shadow=shd,
        flex="1",
        min_width="230px",
        height="100%",
    )


# ═══════════════════════════════════════
#  SECCIÓN PRICING
# ═══════════════════════════════════════
def pricing() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text("PRICING", color=TEAL, font_size="0.78rem",
                    font_weight="700", letter_spacing="0.12em", font_family=FONT_BODY),
            rx.text(
                "Simple, transparent pricing",
                font_family=FONT_DISPLAY,
                font_size=["1.8rem", "2rem", "2.4rem"],
                font_weight="700",
                color=DARK,
                text_align="center",
            ),
            rx.text("No hidden fees. Cancel anytime.", color=GRAY,
                    font_size="0.95rem", font_family=FONT_BODY),
            spacing="3",
            align="center",
            margin_bottom="3rem",
        ),
        rx.flex(
            pricing_card(
                "Starter", "$0/mo", "Perfect to get started",
                ["Up to 100 transactions/mo", "Basic analytics", "Email support"],
            ),
            pricing_card(
                "Growth", "$29/mo", "For scaling businesses",
                ["Unlimited transactions", "Advanced analytics",
                 "Priority support", "Multi-account management"],
                highlighted=True,
            ),
            pricing_card(
                "Enterprise", "Custom", "For large organizations",
                ["Everything in Growth", "Dedicated manager",
                 "SLA guarantee", "Custom integrations"],
            ),
            gap="1.5rem",
            flex_wrap="wrap",
            align="stretch",
            width="100%",
        ),
        padding=["2.5rem 1.5rem", "3rem 2.5rem", "5rem 4rem", "5rem 6rem"],
        background_color=GRAY_LIGHT,
        font_family=FONT_BODY,
        id="pricing",
        width="100%",
    )


# ═══════════════════════════════════════
#  CTA FINAL
# ═══════════════════════════════════════
def cta_section() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(
                "Ready to take control of your finances?",
                font_family=FONT_DISPLAY,
                font_size=["1.8rem", "2.2rem", "2.8rem"],
                font_weight="700",
                color=WHITE,
                text_align="center",
                line_height="1.2",
                max_width="600px",
            ),
            rx.text(
                "Join thousands of businesses already using Finpay.",
                color=TEAL_LIGHT,
                text_align="center",
                font_family=FONT_BODY,
                font_size="1rem",
            ),
            rx.hstack(
                rx.input(
                    placeholder="Enter your business email",
                    background_color="rgba(255,255,255,0.12)",
                    border="1.5px solid rgba(255,255,255,0.3)",
                    color=WHITE,
                    border_radius="8px",
                    padding="0.7rem 1rem",
                    font_size="0.9rem",
                    width=["100%", "280px"],
                    font_family=FONT_BODY,
                    _placeholder={"color": "rgba(255,255,255,0.6)"},
                    _focus={"border_color": WHITE, "outline": "none"},
                ),
                rx.button(
                    "Get Started →",
                    background_color=WHITE,
                    color=TEAL,
                    border_radius="8px",
                    padding="0.7rem 1.5rem",
                    font_weight="700",
                    font_size="0.9rem",
                    border="none",
                    cursor="pointer",
                    font_family=FONT_BODY,
                    _hover={"background_color": TEAL_LIGHT},
                    transition="background-color 0.2s",
                ),
                flex_wrap="wrap",
                spacing="3",
            ),
            spacing="5",
            align="center",
        ),
        background="linear-gradient(135deg, #0F766E 0%, #0D9488 100%)",
        padding=["3rem 1.5rem", "4rem 2.5rem", "6rem 6rem"],
        font_family=FONT_BODY,
        width="100%",
    )


# ═══════════════════════════════════════
#  FOOTER
# ═══════════════════════════════════════
def footer() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                # Marca
                rx.vstack(
                    rx.hstack(
                        rx.box(
                            rx.text("F", color=WHITE, font_weight="700"),
                            background_color=TEAL,
                            border_radius="8px",
                            width="30px",
                            height="30px",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                        rx.text("Finpay", font_family=FONT_DISPLAY,
                                font_weight="700", color=WHITE, font_size="1.1rem"),
                        spacing="2",
                        align="center",
                    ),
                    rx.text(
                        "The financial operating system\nbuilt for modern businesses.",
                        color=GRAY,
                        font_size="0.85rem",
                        max_width="220px",
                        line_height="1.6",
                        font_family=FONT_BODY,
                    ),
                    spacing="3",
                    align="start",
                    flex="1",
                    min_width="180px",
                ),
                # Columnas de links
                rx.hstack(
                    rx.vstack(
                        rx.text("Product", font_weight="600", color=WHITE,
                                font_size="0.9rem", font_family=FONT_BODY),
                        rx.link("Features", href="#features", color=GRAY,
                                font_size="0.85rem", text_decoration="none",
                                _hover={"color": WHITE}, font_family=FONT_BODY),
                        rx.link("Pricing", href="#pricing", color=GRAY,
                                font_size="0.85rem", text_decoration="none",
                                _hover={"color": WHITE}, font_family=FONT_BODY),
                        rx.link("Security", href="#", color=GRAY,
                                font_size="0.85rem", text_decoration="none",
                                _hover={"color": WHITE}, font_family=FONT_BODY),
                        spacing="2",
                        align="start",
                    ),
                    rx.vstack(
                        rx.text("Company", font_weight="600", color=WHITE,
                                font_size="0.9rem", font_family=FONT_BODY),
                        rx.link("About", href="#", color=GRAY, font_size="0.85rem",
                                text_decoration="none", _hover={"color": WHITE},
                                font_family=FONT_BODY),
                        rx.link("Blog", href="#", color=GRAY, font_size="0.85rem",
                                text_decoration="none", _hover={"color": WHITE},
                                font_family=FONT_BODY),
                        rx.link("Careers", href="#", color=GRAY, font_size="0.85rem",
                                text_decoration="none", _hover={"color": WHITE},
                                font_family=FONT_BODY),
                        spacing="2",
                        align="start",
                    ),
                    rx.vstack(
                        rx.text("Support", font_weight="600", color=WHITE,
                                font_size="0.9rem", font_family=FONT_BODY),
                        rx.link("Docs", href="#", color=GRAY, font_size="0.85rem",
                                text_decoration="none", _hover={"color": WHITE},
                                font_family=FONT_BODY),
                        rx.link("Status", href="#", color=GRAY, font_size="0.85rem",
                                text_decoration="none", _hover={"color": WHITE},
                                font_family=FONT_BODY),
                        rx.link("Contact", href="#", color=GRAY, font_size="0.85rem",
                                text_decoration="none", _hover={"color": WHITE},
                                font_family=FONT_BODY),
                        spacing="2",
                        align="start",
                    ),
                    spacing="8",
                    flex_wrap="wrap",
                ),
                justify="between",
                width="100%",
                flex_wrap="wrap",
                gap="2rem",
            ),
            rx.divider(border_color="#1E293B", margin_y="0.25rem"),
            rx.hstack(
                rx.text("© 2025 Finpay. All rights reserved.",
                        color=GRAY, font_size="0.8rem", font_family=FONT_BODY),
                rx.hstack(
                    rx.link("Privacy", href="#", color=GRAY, font_size="0.8rem",
                            text_decoration="none", _hover={"color": WHITE},
                            font_family=FONT_BODY),
                    rx.link("Terms", href="#", color=GRAY, font_size="0.8rem",
                            text_decoration="none", _hover={"color": WHITE},
                            font_family=FONT_BODY),
                    spacing="4",
                ),
                justify="between",
                width="100%",
                flex_wrap="wrap",
                gap="1rem",
            ),
            spacing="0",
            width="100%",
            gap="1.5rem",
        ),
        background_color=DARK,
        padding=["2rem 1.5rem", "3rem 2.5rem", "4rem 6rem"],
        font_family=FONT_BODY,
        width="100%",
        id="footer",
    )


# ═══════════════════════════════════════
#  PÁGINA PRINCIPAL (une todo)
# ═══════════════════════════════════════
def index() -> rx.Component:
    return rx.box(
        # Google Fonts
        rx.el.link(
            rel="preconnect",
            href="https://fonts.googleapis.com",
        ),
        rx.el.link(
            rel="stylesheet",
            href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Sora:wght@600;700;800&display=swap",
        ),
        # Secciones
        navbar(),
        hero(),
        features(),
        stats_banner(),
        pricing(),
        cta_section(),
        footer(),
        width="100%",
        min_height="100vh",
        overflow_x="hidden",
        margin="0",
        padding="0",
    )


# ═══════════════════════════════════════
#  APP
# ═══════════════════════════════════════
app = rx.App(
    style={
        "font_family": FONT_BODY,
        "margin": "0",
        "padding": "0",
        "box_sizing": "border-box",
    },
)
app.add_page(
    index,
    route="/",
    title="Finpay – Financial OS for Modern Business",
    description="Streamline payments and grow faster with Finpay.",
)