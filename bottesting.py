<!DOCTYPE html>

<html lang="en">

<head>

<meta charset="UTF-8">

<meta
    name="viewport"
    content="width=device-width, initial-scale=1.0"
>

<title>Hotel Check-in</title>


<!-- =====================================================
     TELEGRAM MINI APP
====================================================== -->

<script src="https://telegram.org/js/telegram-web-app.js"></script>


<style>

* {
    box-sizing: border-box;
}


body {

    margin: 0;

    padding: 20px;

    font-family:
        Arial,
        sans-serif;

    background: #f4f6f8;

    color: #222;
}


.container {

    max-width: 600px;

    margin: auto;
}


h1 {

    text-align: center;

    margin-bottom: 5px;
}


.subtitle {

    text-align: center;

    color: #666;

    margin-bottom: 25px;
}


.card {

    background: white;

    padding: 20px;

    border-radius: 15px;

    margin-bottom: 15px;

    box-shadow:
        0 2px 8px
        rgba(0,0,0,0.08);
}


label {

    display: block;

    font-weight: bold;

    margin-bottom: 7px;
}


input,
select,
textarea {

    width: 100%;

    padding: 12px;

    border:
        1px solid #ccc;

    border-radius: 8px;

    font-size: 16px;

    margin-bottom: 15px;
}


textarea {

    min-height: 80px;

    resize: vertical;
}


.row {

    display: flex;

    gap: 10px;
}


.row > div {

    flex: 1;
}


/* =====================================================
   ROOM TYPE
====================================================== */

.room-type-section {

    margin-bottom: 20px;
}


.room-type-title {

    font-size: 16px;

    font-weight: bold;

    margin-bottom: 10px;

    padding-bottom: 6px;

    border-bottom:
        1px solid #ddd;
}


.room-type-price {

    color: #1687ff;

    font-weight: normal;
}


.rooms {

    display: grid;

    grid-template-columns:
        repeat(3, 1fr);

    gap: 8px;
}


.room-button {

    padding: 12px 5px;

    border:
        1px solid #ccc;

    background: white;

    border-radius: 8px;

    cursor: pointer;

    font-size: 15px;
}


.room-button.selected {

    background: #1687ff;

    color: white;

    border-color: #1687ff;
}


.room-button:active {

    transform: scale(0.97);
}


.total-box {

    background: #eef6ff;

    padding: 15px;

    border-radius: 10px;

    margin-top: 10px;
}


.total-row {

    display: flex;

    justify-content:
        space-between;

    margin: 7px 0;
}


.grand-total {

    font-size: 22px;

    font-weight: bold;
}


#submitBtn {

    width: 100%;

    padding: 15px;

    border: none;

    border-radius: 10px;

    background: #1687ff;

    color: white;

    font-size: 18px;

    font-weight: bold;

    cursor: pointer;
}


#submitBtn:active {

    transform: scale(0.98);
}


#submitBtn:disabled {

    opacity: 0.6;

    cursor: not-allowed;
}


.error {

    color: #d00;

    font-size: 14px;

    margin-bottom: 10px;
}


.selected-info {

    background: #f1f8ff;

    padding: 10px;

    border-radius: 8px;

    margin-top: 10px;

    font-size: 14px;
}


.room-help {

    color: #666;

    font-size: 14px;

    margin-top: -5px;

    margin-bottom: 15px;
}


.price-list {

    font-size: 14px;

    color: #555;

    margin-top: 5px;
}


</style>

</head>


<body>


<div class="container">


<h1>🏨 Hotel Check-in</h1>


<div class="subtitle">

    សូមបំពេញព័ត៌មានភ្ញៀវ

</div>


<!-- =====================================================
     GUEST INFORMATION
====================================================== -->

<div class="card">

    <h2>👤 Guest Information</h2>


    <label>
        Guest Type / ប្រភេទភ្ញៀវ
    </label>


    <select id="guestType">

        <option value="Walk-in">
            Walk-in
        </option>

        <option value="Booking">
            Booking
        </option>

        <option value="Agency">
            Agency
        </option>

        <option value="Group">
            Group
        </option>

    </select>


    <label>
        Pax / ចំនួនភ្ញៀវ
    </label>


    <input
        type="number"
        id="pax"
        min="1"
        value="1"
    >


    <div class="row">


        <div>

            <label>
                Adult
            </label>


            <input
                type="number"
                id="adult"
                min="0"
                value="1"
            >

        </div>


        <div>

            <label>
                Children
            </label>


            <input
                type="number"
                id="children"
                value="0"
                readonly
            >

        </div>


    </div>

</div>


<!-- =====================================================
     ROOM
====================================================== -->

<div class="card">

    <h2>🚪 Room / បន្ទប់</h2>


    <p class="room-help">

        Select one or more rooms.
        You can select rooms from
        different room types.

    </p>


    <div id="roomsContainer"></div>


    <div class="selected-info">

        Selected Rooms:

        <strong id="selectedRoomDisplay">
            None
        </strong>

    </div>

</div>


<!-- =====================================================
     STAY
====================================================== -->

<div class="card">

    <h2>🗓️ Stay</h2>


    <label>
        Check-in
    </label>


    <input
        type="date"
        id="checkin"
    >


    <label>
        Number of Nights
    </label>


    <input
        type="number"
        id="nights"
        min="1"
        value="1"
    >


    <label>
        Check-out
    </label>


    <input
        type="date"
        id="checkout"
        readonly
    >

</div>


<!-- =====================================================
     PAYMENT
====================================================== -->

<div class="card">

    <h2>💳 Payment</h2>


    <label>
        Payment Status
    </label>


    <select id="paymentStatus">

        <option value="រួចរាល់">
            រួចរាល់
        </option>

        <option value="មិនទាន់រួចរាល់">
            មិនទាន់រួចរាល់
        </option>

    </select>


    <label>
        Payment Method
    </label>


    <select id="paymentMethod">

        <option value="AC">
            AC
        </option>

        <option value="Cash">
            Cash
        </option>

        <option value="Card">
            Card
        </option>

    </select>

</div>


<!-- =====================================================
     CONTACT
====================================================== -->

<div class="card">

    <h2>📞 Contact</h2>


    <label>
        Phone
    </label>


    <input
        type="tel"
        id="phone"
        placeholder="+855"
    >


    <label>
        Note
    </label>


    <textarea
        id="note"
        placeholder="None"
    ></textarea>

</div>


<!-- =====================================================
     TOTAL
====================================================== -->

<div class="card">

    <h2>💰 Summary</h2>


    <div class="total-box">


        <div class="total-row">

            <span>
                Rooms
            </span>

            <span id="roomCount">
                0
            </span>

        </div>


        <div class="total-row">

            <span>
                Price / Night
            </span>

            <span id="perNight">
                $0
            </span>

        </div>


        <div class="total-row">

            <span>
                Nights
            </span>

            <span id="nightDisplay">
                1
            </span>

        </div>


        <hr>


        <div class="total-row grand-total">

            <span>
                #Total
            </span>

            <span id="total">
                $0
            </span>

        </div>


    </div>

</div>


<div
    id="error"
    class="error"
></div>


<button id="submitBtn">

    ✅ Submit Check-in

</button>


</div>


<!-- =====================================================
     JAVASCRIPT
====================================================== -->

<script>


// ========================================================
// TELEGRAM
// ========================================================

const tg =
    window.Telegram.WebApp;


tg.ready();

tg.expand();


// ========================================================
// ROOM INFORMATION
//
// CHANGE YOUR PRICES HERE
//
// IMPORTANT:
// These prices must match bot.py.
// ========================================================

const ROOMS = {

    "Double Room": {

        price: 25,

        rooms: [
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
            "405"
        ]

    },


    "Big + Small": {

        price: 30,

        rooms: [
            "104",
            "105",
            "204",
            "205",
            "304",
            "305",
            "401"
        ]

    },


    "Triple Room": {

        price: 35,

        rooms: [
            "106",
            "107",
            "206",
            "207",
            "306",
            "307"
        ]

    },


    "Standard Twin": {

        price: 25,

        rooms: [
            "108",
            "109",
            "208",
            "308",
            "309",
            "402",
            "404",
            "406",
            "407"
        ]

    },


    "Family Room": {

        price: 25,

        rooms: [
            "110",
            "210",
            "310",
            "408"
        ]

    }

};


// ========================================================
// SELECTED ROOMS
// ========================================================

let selectedRooms = [];


// ========================================================
// CREATE ROOM BUTTONS
// ========================================================

function createRooms() {


    const container =
        document.getElementById(
            "roomsContainer"
        );


    container.innerHTML = "";


    Object.entries(ROOMS)
        .forEach(
            ([roomType, information]) => {


        const section =
            document.createElement(
                "div"
            );


        section.className =
            "room-type-section";


        // ==================================================
        // TITLE
        // ==================================================

        const title =
            document.createElement(
                "div"
            );


        title.className =
            "room-type-title";


        title.innerHTML =

            `${roomType}
             <span class="room-type-price">
             — $${information.price}/night
             </span>`;


        section.appendChild(
            title
        );


        // ==================================================
        // ROOM BUTTONS
        // ==================================================

        const roomsDiv =
            document.createElement(
                "div"
            );


        roomsDiv.className =
            "rooms";


        information.rooms.forEach(
            roomNumber => {


            const button =
                document.createElement(
                    "button"
                );


            button.type =
                "button";


            button.className =
                "room-button";


            button.textContent =
                roomNumber;


            button.dataset.room =
                roomNumber;


            button.dataset.type =
                roomType;


            button.dataset.price =
                information.price;


            button.addEventListener(
                "click",
                () => {

                    toggleRoom(
                        roomNumber,
                        roomType,
                        information.price,
                        button
                    );

                }
            );


            roomsDiv.appendChild(
                button
            );

        });


        section.appendChild(
            roomsDiv
        );


        container.appendChild(
            section
        );

    });

}


// ========================================================
// SELECT / UNSELECT ROOM
// ========================================================

function toggleRoom(
    roomNumber,
    roomType,
    price,
    button
) {


    const existingIndex =
        selectedRooms.findIndex(
            room =>
                room.number ===
                roomNumber
        );


    if (
        existingIndex === -1
    ) {


        // ADD ROOM

        selectedRooms.push({

            number:
                roomNumber,

            type:
                roomType,

            price:
                price

        });


        button.classList.add(
            "selected"
        );


    } else {


        // REMOVE ROOM

        selectedRooms.splice(
            existingIndex,
            1
        );


        button.classList.remove(
            "selected"
        );

    }


    updateSummary();

}


// ========================================================
// UPDATE SUMMARY
// ========================================================

function updateSummary() {


    const roomCount =
        selectedRooms.length;


    let pricePerNight = 0;


    selectedRooms.forEach(
        room => {

            pricePerNight +=
                Number(
                    room.price
                );

        }
    );


    const nights =
        Number(
            document.getElementById(
                "nights"
            ).value
        ) || 0;


    const total =
        pricePerNight * nights;


    document.getElementById(
        "roomCount"
    ).textContent =
        roomCount;


    document.getElementById(
        "perNight"
    ).textContent =
        `$${pricePerNight}`;


    document.getElementById(
        "nightDisplay"
    ).textContent =
        nights;


    document.getElementById(
        "total"
    ).textContent =
        `$${total}`;


    // ====================================================
    // SELECTED ROOM DISPLAY
    // ====================================================

    const display =
        document.getElementById(
            "selectedRoomDisplay"
        );


    if (
        selectedRooms.length === 0
    ) {

        display.textContent =
            "None";

    } else {

        display.textContent =
            selectedRooms
                .map(
                    room =>
                        `${room.number}`
                )
                .join(", ");

    }

}


// ========================================================
// PAX / ADULT / CHILDREN
// ========================================================

function updateChildren() {


    const pax =
        Number(
            document.getElementById(
                "pax"
            ).value
        ) || 0;


    let adult =
        Number(
            document.getElementById(
                "adult"
            ).value
        ) || 0;


    if (adult > pax) {

        adult = pax;

        document.getElementById(
            "adult"
        ).value =
            adult;

    }


    const children =
        Math.max(
            pax - adult,
            0
        );


    document.getElementById(
        "children"
    ).value =
        children;

}


// ========================================================
// CHECK-OUT CALCULATION
// ========================================================

function updateCheckout() {


    const checkin =
        document.getElementById(
            "checkin"
        ).value;


    const nights =
        Number(
            document.getElementById(
                "nights"
            ).value
        ) || 0;


    if (
        !checkin ||
        nights < 1
    ) {

        document.getElementById(
            "checkout"
        ).value =
            "";

        return;

    }


    const date =
        new Date(
            checkin + "T00:00:00"
        );


    date.setDate(
        date.getDate()
        + nights
    );


    const year =
        date.getFullYear();


    const month =
        String(
            date.getMonth() + 1
        ).padStart(
            2,
            "0"
        );


    const day =
        String(
            date.getDate()
        ).padStart(
            2,
            "0"
        );


    document.getElementById(
        "checkout"
    ).value =
        `${year}-${month}-${day}`;

}


// ========================================================
// EVENTS
// ========================================================

document.getElementById(
    "pax"
).addEventListener(
    "input",
    updateChildren
);


document.getElementById(
    "adult"
).addEventListener(
    "input",
    updateChildren
);


document.getElementById(
    "nights"
).addEventListener(
    "input",
    () => {

        updateCheckout();

        updateSummary();

    }
);


document.getElementById(
    "checkin"
).addEventListener(
    "change",
    updateCheckout
);


// ========================================================
// SUBMIT
// ========================================================

document.getElementById(
    "submitBtn"
).addEventListener(
    "click",
    submitForm
);


// ========================================================
// SUBMIT FUNCTION
// ========================================================

function submitForm() {


    const error =
        document.getElementById(
            "error"
        );


    error.textContent =
        "";


    // ====================================================
    // GUEST DATA
    // ====================================================

    const guestType =
        document.getElementById(
            "guestType"
        ).value;


    const pax =
        Number(
            document.getElementById(
                "pax"
            ).value
        ) || 0;


    const adult =
        Number(
            document.getElementById(
                "adult"
            ).value
        ) || 0;


    const children =
        Math.max(
            pax - adult,
            0
        );


    // ====================================================
    // VALIDATION
    // ====================================================

    if (pax < 1) {

        error.textContent =
            "❌ Please enter Pax.";

        return;

    }


    if (adult > pax) {

        error.textContent =
            "❌ Adult cannot be greater than Pax.";

        return;

    }


    if (
        selectedRooms.length === 0
    ) {

        error.textContent =
            "❌ Please select at least one room.";

        return;

    }


    const checkin =
        document.getElementById(
            "checkin"
        ).value;


    const nights =
        Number(
            document.getElementById(
                "nights"
            ).value
        ) || 0;


    const checkout =
        document.getElementById(
            "checkout"
        ).value;


    if (!checkin) {

        error.textContent =
            "❌ Please select check-in date.";

        return;

    }


    if (nights < 1) {

        error.textContent =
            "❌ Number of nights must be at least 1.";

        return;

    }


    // ====================================================
    // PAYMENT
    // ====================================================

    const paymentStatus =
        document.getElementById(
            "paymentStatus"
        ).value;


    const paymentMethod =
        document.getElementById(
            "paymentMethod"
        ).value;


    // ====================================================
    // CONTACT
    // ====================================================

    const phone =
        document.getElementById(
            "phone"
        ).value.trim();


    const note =
        document.getElementById(
            "note"
        ).value.trim()
        || "None";


    // ====================================================
    // SEND DATA
    // ====================================================

    const data = {

        guest_type:
            guestType,

        pax:
            pax,

        adult:
            adult,

        children:
            children,

        rooms:
            selectedRooms,

        nights:
            nights,

        checkin:
            checkin,

        checkout:
            checkout,

        payment_status:
            paymentStatus,

        payment_method:
            paymentMethod,

        phone:
            phone,

        note:
            note
    };


    // ====================================================
    // DISABLE BUTTON
    // ====================================================

    const button =
        document.getElementById(
            "submitBtn"
        );


    button.disabled =
        true;


    button.textContent =
        "⏳ Sending...";


    // ====================================================
    // SEND TO TELEGRAM BOT
    // ====================================================

    try {

        tg.sendData(
            JSON.stringify(data)
        );

    } catch (e) {

        console.error(e);


        error.textContent =
            "❌ Could not send information.";


        button.disabled =
            false;


        button.textContent =
            "✅ Submit Check-in";

    }

}


// ========================================================
// INITIALIZE
// ========================================================

createRooms();

updateChildren();

updateCheckout();

updateSummary();


</script>


</body>

</html>
