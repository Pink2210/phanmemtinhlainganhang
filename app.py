<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Savings Calculator</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f0f4f8;
            padding: 20px;
        }

        .container {
            max-width: 450px;
            margin: auto;
            background: white;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 4px 15px #0001;
        }

        h1 {
            text-align: center;
            color: #2167b2;
        }

        label {
            display: block;
            margin-top: 15px;
            font-weight: bold;
        }

        input, select {
            width: 100%;
            padding: 10px;
            margin-top: 5px;
            box-sizing: border-box;
            border: 1px solid #ccc;
            border-radius: 8px;
        }

        button {
            width: 100%;
            margin-top: 20px;
            padding: 12px;
            background: #2167b2;
            color: white;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            cursor: pointer;
        }

        button:hover {
            background: #164f8c;
        }

        .result {
            margin-top: 25px;
            padding: 15px;
            background: #eaf3ff;
            border-radius: 10px;
        }

        .receive {
            color: #16804a;
            font-size: 25px;
            font-weight: bold;
            word-break: break-word;
        }
    </style>
</head>

<body>

<div class="container">
    <h1>Savings Calculator</h1>

    <label>Principal (VNĐ)</label>
    <input type="number" id="principal" value="100000000" min="1">

    <label>Term</label>
    <input type="number" id="term" value="12" min="0.01">

    <label>Term unit</label>
    <select id="unit">
        <option value="12">Months</option>
        <option value="1">Years</option>
    </select>

    <label>Interest rate (%/year)</label>
    <input type="number" id="rate" value="5.5" min="0">

    <label>Interest method</label>
    <select id="method">
        <option value="simple">Simple interest</option>
        <option value="compound">Compound interest</option>
    </select>

    <label>Compound frequency</label>
    <select id="frequency">
        <option value="12">Monthly</option>
        <option value="4">Quarterly</option>
        <option value="2">Every 6 months</option>
        <option value="1">Yearly</option>
    </select>

    <button onclick="calculateInterest()">Calculate</button>

    <div class="result">
        <p>Interest:</p>
        <h3 id="interest">0 VNĐ</h3>

        <p>Receive money (principal + interest):</p>
        <div class="receive" id="receive">0 VNĐ</div>
    </div>
</div>

<script>
function calculateInterest() {
    const principal = Number(
        document.getElementById("principal").value
        );

    const term = Number(
        document.getElementById("term").value
    );

    const unit = Number(
        document.getElementById("unit").value
    );

    const rate = Number(
        document.getElementById("rate").value
    ) / 100;

    const method = document.getElementById("method").value;

    const frequency = Number(
        document.getElementById("frequency").value
    );

    if (
        principal <= 0 ||
        term <= 0 ||
        rate < 0 ||
        !Number.isFinite(principal) ||
        !Number.isFinite(term) ||
        !Number.isFinite(rate)
    ) {
        alert("Please enter valid information!");
        return;
    }

    // Convert term to years
    const years = term / unit;

    let totalMoney;
    let interest;

    if (method === "simple") {
        // Simple interest
        interest = principal * rate * years;
        totalMoney = principal + interest;

    } else {
        // Compound interest
        totalMoney = principal *
            Math.pow(1 + rate / frequency,
                    frequency * years);

        interest = totalMoney - principal;
    }

    document.getElementById("interest").innerText =
        Math.round(interest).toLocaleString("vi-VN") + " VNĐ";

    document.getElementById("receive").innerText =
        Math.round(totalMoney).toLocaleString("vi-VN") + " VNĐ";
}
</script>

</body>
</html>
