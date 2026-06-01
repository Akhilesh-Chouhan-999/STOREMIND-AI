import { useEffect, useState } from "react";
import api from "../services/api";

function AnomalyAlerts() {
    const [anomalies, setAnomalies] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        api.get("/anomalies")
            .then((res) => {
                setAnomalies(res.data);
            })
            .catch((err) => {
                console.error("Failed to load anomalies:", err);
            })
            .finally(() => {
                setLoading(false);
            });
    }, []);

    if (loading) {
        return <p style={{ color: "#94a3b8" }}>Scanning store anomalies...</p>;
    }

    if (anomalies.length === 0) {
        return null;
    }

    const getSeverityStyles = (severity) => {
        switch (severity.toLowerCase()) {
            case "high":
                return {
                    borderLeft: "6px solid #ef4444",
                    background: "rgba(239, 68, 68, 0.15)",
                    badgeColor: "#ef4444"
                };
            case "medium":
                return {
                    borderLeft: "6px solid #f97316",
                    background: "rgba(249, 115, 22, 0.15)",
                    badgeColor: "#f97316"
                };
            case "low":
                return {
                    borderLeft: "6px solid #eab308",
                    background: "rgba(234, 179, 8, 0.1)",
                    badgeColor: "#eab308"
                };
            default:
                return {
                    borderLeft: "6px solid #10b981",
                    background: "rgba(16, 185, 129, 0.12)",
                    badgeColor: "#10b981"
                };
        }
    };

    return (
        <div
            style={{
                background: "#1e293b",
                padding: "25px",
                borderRadius: "16px",
                boxShadow: "0 10px 25px rgba(0,0,0,0.3)",
                marginBottom: "30px",
                border: "1px solid #334155"
            }}
        >
            <h2
                style={{
                    color: "white",
                    margin: "0 0 20px 0",
                    display: "flex",
                    alignItems: "center",
                    gap: "10px"
                }}
            >
                🚨 Active Operational Anomalies
            </h2>

            <div
                style={{
                    display: "flex",
                    flexDirection: "column",
                    gap: "15px"
                }}
            >
                {anomalies.map((anomaly, idx) => {
                    const styles = getSeverityStyles(anomaly.severity);
                    return (
                        <div
                            key={idx}
                            style={{
                                padding: "16px 20px",
                                borderRadius: "10px",
                                background: styles.background,
                                borderLeft: styles.borderLeft,
                                color: "white",
                                transition: "all 0.3s ease",
                                cursor: "default"
                            }}
                            onMouseEnter={(e) => {
                                e.currentTarget.style.transform = "translateX(5px)";
                                e.currentTarget.style.background = styles.background.replace("0.1", "0.2");
                            }}
                            onMouseLeave={(e) => {
                                e.currentTarget.style.transform = "translateX(0)";
                                e.currentTarget.style.background = styles.background;
                            }}
                        >
                            <div
                                style={{
                                    display: "flex",
                                    justifyContent: "space-between",
                                    alignItems: "center",
                                    marginBottom: "8px"
                                }}
                            >
                                <span
                                    style={{
                                        fontWeight: "bold",
                                        fontSize: "1.1rem",
                                        letterSpacing: "0.5px"
                                    }}
                                >
                                    {anomaly.type.replace(/_/g, " ")}
                                </span>

                                <span
                                    style={{
                                        fontSize: "0.8rem",
                                        fontWeight: "bold",
                                        textTransform: "uppercase",
                                        padding: "3px 8px",
                                        borderRadius: "20px",
                                        background: styles.badgeColor,
                                        color: "black"
                                    }}
                                >
                                    {anomaly.severity}
                                </span>
                            </div>

                            <p style={{ color: "#e2e8f0", fontSize: "0.95rem", margin: "0 0 8px 0", lineHeight: "1.4" }}>
                                {anomaly.message}
                            </p>

                            <p style={{ color: "#94a3b8", fontSize: "0.85rem", margin: 0, fontStyle: "italic" }}>
                                💡 Recommendation: {anomaly.recommendation}
                            </p>
                        </div>
                    );
                })}
            </div>
        </div>
    );
}

export default AnomalyAlerts;
