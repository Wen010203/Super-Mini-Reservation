import json

from telegram import (
    Update,
    ReplyKeyboardMarkup,
    KeyboardButton,
    WebAppInfo,
)

from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)


# ============================================================
# BOT TOKEN
# ============================================================

# IMPORTANT:
# Put your NEW token here after regenerating it with @BotFather.

TOKEN = "8851453924:AAHwlFnWdkwWNuvUYW1fdKkZNkTGPM7oOjk"


# ============================================================
# WEB APP URL
# ============================================================

WEB_APP_URL = (
    "https://wen010203.github.io/"
    "Mini-Mini-hotel-Reservation-/"
)


# ============================================================
# ROOM INFORMATION
#
# YOU CAN CHANGE YOUR PRICES HERE
# ============================================================

ROOMS = {

    "Double Room": {

        "price": 25,

        "rooms": [
            "101",
            "102",
            "103",
            "201",
            "202",
            "203",
            "209",
            "301",
            "302",
            "303",
            "403",
            "405",
        ],
    },


    "Big + Small": {

        "price": 30,

        "rooms": [
            "104",
            "105",
            "204",
            "205",
            "304",
            "305",
            "401",
        ],
    },


    "Triple Room": {

        "price": 35,

        "rooms": [
            "106",
            "107",
            "206",
            "207",
            "306",
            "307",
        ],
    },


    "Standard Twin": {

        "price": 25,

        "rooms": [
            "108",
            "109",
            "208",
            "308",
            "309",
            "402",
            "404",
            "406",
            "407",
        ],
    },


    "Family Room": {

        "price": 25,

        "rooms": [
            "110",
            "210",
            "310",
            "408",
        ],
    },
}


# ============================================================
# CREATE ROOM PRICE LOOKUP
# ============================================================

ROOM_PRICES = {}

ROOM_TYPES = {}


for room_type, information in ROOMS.items():

    price = information["price"]

    ROOM_TYPES[room_type] = {
        "price": price,
        "rooms": information["rooms"],
    }

    for room_number in information["rooms"]:

        ROOM_PRICES[room_number] = price


# ============================================================
# START
# ============================================================

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    keyboard = [

        [
            KeyboardButton(
                text="🏨 Open Hotel Check-in",

                web_app=WebAppInfo(
                    url=WEB_APP_URL
                ),
            )
        ]

    ]


    await update.message.reply_text(

        "🏨 HOTEL CHECK-IN\n\n"

        "Press the button below to open "
        "the hotel check-in form.\n\n"

        "សូមចុចប៊ូតុងខាងក្រោម "
        "ដើម្បីបើកទម្រង់ Check-in៖",

        reply_markup=ReplyKeyboardMarkup(

            keyboard,

            resize_keyboard=True,

        ),
    )


# ============================================================
# RECEIVE WEB APP DATA
# ============================================================

async def receive_web_app_data(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    # ========================================================
    # READ DATA
    # ========================================================

    try:

        raw_data = (
            update.effective_message
            .web_app_data
            .data
        )

        data = json.loads(raw_data)

    except Exception as error:

        print(
            "Web App Data Error:",
            error
        )

        await update.message.reply_text(
            "❌ Could not read the check-in information."
        )

        return


    # ========================================================
    # GUEST TYPE
    # ========================================================

    guest_type = data.get(
        "guest_type",
        "-"
    )


    # ========================================================
    # PAX
    # ========================================================

    try:

        pax = int(
            data.get(
                "pax",
                0
            )
        )

    except (ValueError, TypeError):

        pax = 0


    # ========================================================
    # ADULT
    # ========================================================

    try:

        adult = int(
            data.get(
                "adult",
                0
            )
        )

    except (ValueError, TypeError):

        adult = 0


    # ========================================================
    # CHILDREN
    # ========================================================

    children = max(
        pax - adult,
        0
    )


    # ========================================================
    # ROOMS
    # ========================================================

    selected_rooms = data.get(
        "rooms",
        []
    )


    if not isinstance(
        selected_rooms,
        list
    ):

        selected_rooms = []


    # ========================================================
    # GET ROOM NUMBERS
    # ========================================================

    room_numbers = []


    for room in selected_rooms:

        if isinstance(
            room,
            dict
        ):

            room_number = str(
                room.get(
                    "number",
                    ""
                )
            )

        else:

            room_number = str(
                room
            )


        if room_number:

            room_numbers.append(
                room_number
            )


    # ========================================================
    # REMOVE DUPLICATES
    # ========================================================

    room_numbers = list(
        dict.fromkeys(
            room_numbers
        )
    )


    # ========================================================
    # CALCULATE PRICE PER NIGHT
    # ========================================================

    price_per_night = 0


    for room_number in room_numbers:

        price = ROOM_PRICES.get(
            room_number,
            0
        )

        price_per_night += price


    # ========================================================
    # NIGHTS
    # ========================================================

    try:

        nights = int(
            data.get(
                "nights",
                0
            )
        )

    except (ValueError, TypeError):

        nights = 0


    # ========================================================
    # TOTAL
    # ========================================================

    total = (
        price_per_night
        * nights
    )


    # ========================================================
    # DATES
    # ========================================================

    checkin_text = data.get(
        "checkin",
        "-"
    )


    checkout_text = data.get(
        "checkout",
        "-"
    )


    # ========================================================
    # PAYMENT
    # ========================================================

    payment_status = data.get(
        "payment_status",
        "-"
    )


    payment_method = data.get(
        "payment_method",
        "-"
    )


    # ========================================================
    # PHONE
    # ========================================================

    phone = data.get(
        "phone",
        "-"
    )


    # ========================================================
    # NOTE
    # ========================================================

    note = data.get(
        "note",
        "None"
    )


    if not note:

        note = "None"


    # ========================================================
    # ROOM TEXT
    # ========================================================

    rooms_text = ", ".join(
        room_numbers
    )


    if not rooms_text:

        rooms_text = "-"


    # ========================================================
    # ROOM TYPE / PRICE DETAILS
    #
    # This shows each room and its price.
    # ========================================================

    room_price_lines = []


    for room_number in room_numbers:

        room_price = ROOM_PRICES.get(
            room_number,
            0
        )

        room_price_lines.append(
            f"{room_number} (${room_price:.0f})"
        )


    room_price_text = ", ".join(
        room_price_lines
    )


    # ========================================================
    # FINAL MESSAGE
    # ========================================================

    message = (

        f"🏨 HOTEL CHECK-IN\n\n"

        f"សួស្តីបងភ្ញៀវ {guest_type} "
        f"{pax}នាក់\n"

        f"(Adult: {adult}, "
        f"Children: {children})\n\n"

        f"🚪 Room: {rooms_text}\n"

        f"💵 Room Price: "
        f"{room_price_text}\n\n"

        f"🛏️ Price / Night: "
        f"${price_per_night:.0f}\n"

        f"🌙 Nights: {nights}\n"

        f"💰 #Total: "
        f"${total:.0f}\n"

        f"💳 #Payment: "
        f"{payment_status} "
        f"({payment_method})\n\n"

        f"🗓️ Check-in: "
        f"{checkin_text}\n"

        f"🗓️ Check-out: "
        f"{checkout_text}\n\n"

        f"📞 Phone: {phone}\n"

        f"📝 Note: {note}"
    )


    # ========================================================
    # SEND FINAL MESSAGE
    # ========================================================

    await update.message.reply_text(
        message
    )


    # ========================================================
    # CONFIRMATION
    # ========================================================

    await update.message.reply_text(

        "✅ Check-in saved successfully.\n\n"

        "Press /start to register another guest."
    )


# ============================================================
# MAIN
# ============================================================

def main():

    application = (
        Application
        .builder()
        .token(TOKEN)
        .build()
    )


    # ========================================================
    # /start
    # ========================================================

    application.add_handler(

        CommandHandler(
            "start",
            start
        )
    )


    # ========================================================
    # WEB APP DATA
    # ========================================================

    application.add_handler(

        MessageHandler(
            filters.StatusUpdate.WEB_APP_DATA,
            receive_web_app_data
        )
    )


    # ========================================================
    # RUN BOT
    # ========================================================

    print(
        "🏨 Hotel Check-in Bot is running..."
    )


    application.run_polling()


# ============================================================
# RUN
# ============================================================

if __name__ == "__main__":

    main()
