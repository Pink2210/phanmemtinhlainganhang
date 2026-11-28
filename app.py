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
