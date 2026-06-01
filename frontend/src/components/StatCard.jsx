function StatCard({ title, value }) {
    return (
        <div
            style={{
                background: "linear-gradient(135deg,#1e293b,#334155)",
                padding: "25px",
                borderRadius: "16px",
                textAlign: "center",
                boxShadow: "0 10px 25px rgba(0,0,0,0.3)"
            }}
        >
            <h3
                style={{
                    color: "#94a3b8",
                    marginBottom: "15px"
                }}
            >
                {title}
            </h3>

            <h1
                style={{
                    color: "#38bdf8",
                    fontSize: "2.5rem",
                    margin: 0
                }}
            >
                {value}
            </h1>
        </div>
    );
}

export default StatCard;