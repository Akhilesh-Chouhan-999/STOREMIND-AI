import { useEffect, useState } from "react";
import api from "../services/api";

function HeatmapChart() {

    const [data, setData] = useState({});

    useEffect(() => {

        api.get("/heatmap")
            .then((res) => {

                setData(res.data);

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
                Shelf Attention Heatmap
            </h2>

            {
                Object.entries(data).map(
                    ([zone, score]) => (

                        <div
                            key={zone}
                            style={{
                                marginBottom: "15px"
                            }}
                        >

                            <div
                                style={{
                                    display: "flex",
                                    justifyContent: "space-between"
                                }}
                            >

                                <span
                                    style={{
                                        color: "black"
                                    }}
                                >
                                    {zone}
                                </span>

                                <span
                                    style={{
                                        color: "black"
                                    }}
                                >
                                    {score}s
                                </span>

                            </div>

                            <div
                                style={{
                                    height: "25px",
                                    background: "#eee",
                                    borderRadius: "5px"
                                }}
                            >

                                <div
                                    style={{
                                        height: "100%",
                                        width: `${score * 3}%`,
                                        background: "orange",
                                        borderRadius: "5px"
                                    }}
                                />

                            </div>

                        </div>
                    )
                )
            }

        </div>
    );
}

export default HeatmapChart;