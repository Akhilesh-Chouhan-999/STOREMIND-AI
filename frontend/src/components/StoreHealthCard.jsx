function StoreHealthCard({ metrics, funnel }) {

    const score = Math.min(
        100,
        Math.round(
            funnel.conversionRate +
            metrics.avgDwellTime * 10 +
            20
        )
    );

    let status = "Excellent";

    if (score < 60) {
        status = "Needs Improvement";
    } else if (score < 80) {
        status = "Good";
    }

    return (
        <div
            style={{
                background: "#0f766e",
                padding: "25px",
                borderRadius: "12px",
                marginBottom: "30px",
                textAlign: "center",
                color: "white"
            }}
        >
            <h2>
                Store Health Score
            </h2>

            <h1
                style={{
                    fontSize: "4rem",
                    margin: "10px 0"
                }}
            >
                {score}
            </h1>

            <h3>
                {status}
            </h3>
        </div>
    );
}

export default StoreHealthCard;