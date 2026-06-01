import { useEffect, useState } from "react";
import api from "../services/api";

function InsightsPanel() {

    const [insights, setInsights] =
        useState(null);

    useEffect(() => {

        api.get("/insights")
            .then((res) => {

                setInsights(
                    res.data
                );
            });

    }, []);

    if (!insights) {

        return null;
    }

    return (

        <div
            style={{
                display: "grid",
                gridTemplateColumns:
                    "1fr 1fr",
                gap: "20px",
                marginBottom: "40px"
            }}
        >

            <div
                style={{
                    background: "#14532d",
                    padding: "20px",
                    borderRadius: "12px"
                }}
            >

                <h2>
                    🏆 Best Zone
                </h2>

                <h3>
                    {
                        insights.bestZone.name
                    }
                </h3>

                <p>
                    Visitors:
                    {" "}
                    {
                        insights.bestZone.visitors
                    }
                </p>

                <p>
                    Avg Dwell:
                    {" "}
                    {
                        insights.bestZone.avgDwell
                    }
                    s
                </p>

            </div>

            <div
                style={{
                    background: "#7f1d1d",
                    padding: "20px",
                    borderRadius: "12px"
                }}
            >

                <h2>
                    ⚠️ Needs Attention
                </h2>

                <h3>
                    {
                        insights.worstZone.name
                    }
                </h3>

                <p>
                    Visitors:
                    {" "}
                    {
                        insights.worstZone.visitors
                    }
                </p>

                <p>
                    Avg Dwell:
                    {" "}
                    {
                        insights.worstZone.avgDwell
                    }
                    s
                </p>

            </div>

        </div>
    );
}

export default InsightsPanel;