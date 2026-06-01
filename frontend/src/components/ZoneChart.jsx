import { useEffect, useState } from "react";
import api from "../services/api";

import {
    BarChart,
    Bar,
    XAxis,
    YAxis,
    Tooltip,
    CartesianGrid,
    ResponsiveContainer
} from "recharts";

function ZoneChart() {

    const [chartData, setChartData] = useState([]);

    useEffect(() => {

        api.get("/zone-analytics")
            .then((res) => {

                const formatted =
                    Object.entries(res.data).map(
                        ([zone, visitors]) => ({
                            zone,
                            visitors
                        })
                    );

                setChartData(formatted);
            })
            .catch((err) => {

                console.error(err);
            });

    }, []);

    return (

        <div
            style={{
                width: "100%",
                height: 400,
                marginTop: "40px",
                background: "#fff",
                padding: "20px",
                borderRadius: "10px"
            }}
        >
            <h2
                style={{
                    color: "black",
                    marginBottom: "20px"
                }}
            >
                Zone Visitors
            </h2>

            <ResponsiveContainer
                width="100%"
                height="100%"
            >

                <BarChart data={chartData}>

                    <CartesianGrid strokeDasharray="3 3" />

                    <XAxis dataKey="zone" />

                    <YAxis />

                    <Tooltip />

                    <Bar
                        dataKey="visitors"
                    />

                </BarChart>

            </ResponsiveContainer>

        </div>
    );
}

export default ZoneChart;