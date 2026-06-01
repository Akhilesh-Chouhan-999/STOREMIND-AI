import { useEffect, useState } from "react";
import api from "../services/api";

import StatCard from "../components/StatCard";
import StoreHealthCard from "../components/StoreHealthCard";
import AnomalyAlerts from "../components/AnomalyAlerts";
import InsightsPanel from "../components/InsightsPanel";
import TopBrandsChart from "../components/TopBrandsChart";
import ZoneChart from "../components/ZoneChart";
import HeatmapChart from "../components/HeatmapChart";
import ZoneDwellChart from "../components/ZoneDwellChart";

function Dashboard() {
    const [data, setData] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    useEffect(() => {
        const fetchDashboard = async () => {
            try {
                const res = await api.get("/dashboard-v2");

                console.log("Dashboard Response:");
                console.log(res.data);

                setData(res.data);
            } catch (err) {
                console.error(err);
                setError("Failed to connect to backend");
            } finally {
                setLoading(false);
            }
        };

        fetchDashboard();
    }, []);

    if (loading) {
        return (
            <h1
                style={{
                    color: "white",
                    textAlign: "center",
                    marginTop: "50px"
                }}
            >
                Loading...
            </h1>
        );
    }

    if (error) {
        return (
            <h1
                style={{
                    color: "red",
                    textAlign: "center",
                    marginTop: "50px"
                }}
            >
                {error}
            </h1>
        );
    }

    if (!data) {
        return (
            <h1
                style={{
                    color: "white",
                    textAlign: "center",
                    marginTop: "50px"
                }}
            >
                No Data Found
            </h1>
        );
    }

    return (
        <div
            style={{
                maxWidth: "95vw",
                margin: "0 auto",
                padding: "30px"
            }}
        >
            <h1
                style={{
                    textAlign: "center",
                    color: "white",
                    marginBottom: "30px",
                    fontSize: "3rem"
                }}
            >
                StoreMind AI Dashboard
            </h1>

            {/* KPI Cards */}

            <div
                style={{
                    display: "grid",
                    gridTemplateColumns:
                        "repeat(auto-fit, minmax(220px, 1fr))",
                    gap: "20px",
                    marginBottom: "30px"
                }}
            >
                <StatCard
                    title="Visitors"
                    value={data.metrics.totalVisitors}
                />

                <StatCard
                    title="Avg Dwell Time"
                    value={data.metrics.avgDwellTime}
                />

                <StatCard
                    title="Transactions"
                    value={data.funnel.transactions}
                />

                <StatCard
                    title="Conversion Rate"
                    value={`${data.funnel.conversionRate}%`}
                />

                <StatCard
                    title="Revenue"
                    value={`₹${data.conversion.totalRevenue}`}
                />

                <StatCard
                    title="Avg Basket"
                    value={`₹${data.conversion.avgBasketValue}`}
                />
            </div>

            {/* Store Health Score */}

            <StoreHealthCard
                metrics={data.metrics}
                funnel={data.funnel}
            />

            {/* Operational Anomalies Alert Panel */}
            <AnomalyAlerts />

            {/* AI Insights */}

            <div
                style={{
                    marginBottom: "20px"
                }}
            >
                <h2
                    style={{
                        color: "white",
                        textAlign: "center"
                    }}
                >
                    AI Generated Retail Insights
                </h2>
            </div>

            <InsightsPanel />

            {/* Executive Summary */}

            <div
                style={{
                    background: "#1e293b",
                    padding: "25px",
                    borderRadius: "12px",
                    marginBottom: "30px",
                    color: "white"
                }}
            >
                <h2>
                    AI Generated Executive Summary
                </h2>

                <ul
                    style={{
                        lineHeight: "2"
                    }}
                >
                    <li>
                        {data.metrics.totalVisitors}
                        {" "}visitors detected
                    </li>

                    <li>
                        {data.funnel.transactions}
                        {" "}transactions completed
                    </li>

                    <li>
                        Conversion Rate:
                        {" "}
                        {data.funnel.conversionRate}%
                    </li>

                    <li>
                        Faces Canada generated
                        highest customer engagement
                    </li>

                    <li>
                        Good Vibes requires
                        merchandising attention
                    </li>

                    <li>
                        Total Revenue:
                        {" "}
                        ₹{data.conversion.totalRevenue}
                    </li>
                </ul>
            </div>

            {/* Top Brands Revenue */}

            <TopBrandsChart
                brands={data.topBrands}
            />

            {/* Zone Visitors */}

            <ZoneChart />

            {/* Shelf Attention Heatmap */}

            <HeatmapChart />

            {/* Zone Dwell Analytics */}

            <ZoneDwellChart />
        </div>
    );
}

export default Dashboard;