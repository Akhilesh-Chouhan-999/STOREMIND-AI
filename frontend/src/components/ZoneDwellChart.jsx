import { useEffect, useState } from "react";
import api from "../services/api";

import {
    BarChart,
    Bar,
    XAxis,
    YAxis,
    Tooltip,
    ResponsiveContainer,
    CartesianGrid
} from "recharts";

function ZoneDwellChart() {

    const [chartData, setChartData] = useState([]);

    useEffect(() => {

        api.get("/zone-dwell")
            .then((res) => {

                const formatted =
                    Object.entries(res.data)
                        .map(
                            ([zone, data]) => ({
                                zone,
                                dwell:
                                    data.avgDwellTime
                            })
                        );

                setChartData(
                    formatted
                );
            });

    }, []);

    return (

        <div
            style={{
                background: "#fff",
                padding: "20px",
                borderRadius: "10px",
                marginTop: "40px"
            }}
        >

            <h2
                style={{
                    color: "black"
                }}
            >
                Average Zone Dwell Time
            </h2>

            <ResponsiveContainer
                width="100%"
                height={400}
            >

                <BarChart
                    data={chartData}
                >

                    <CartesianGrid
                        strokeDasharray="3 3"
                    />

                    <XAxis
                        dataKey="zone"
                    />

                    <YAxis />

                    <Tooltip />

                    <Bar
                        dataKey="dwell"
                    />

                </BarChart>

            </ResponsiveContainer>

        </div>
    );
}

export default ZoneDwellChart;