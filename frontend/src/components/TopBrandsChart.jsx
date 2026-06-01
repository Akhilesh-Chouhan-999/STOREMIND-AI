import {
    BarChart,
    Bar,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer
} from "recharts";

function TopBrandsChart({ brands }) {

    const chartData = Object.entries(brands).map(
        ([brand, revenue]) => ({
            brand,
            revenue
        })
    );

    return (
        <div
            style={{
                background: "#1e293b",
                padding: "20px",
                borderRadius: "12px",
                marginBottom: "40px"
            }}
        >
            <h2
                style={{
                    textAlign: "center",
                    marginBottom: "20px"
                }}
            >
                Top Brands Revenue
            </h2>

            <div
                style={{
                    width: "100%",
                    height: "400px"
                }}
            >
                <ResponsiveContainer>
                    <BarChart data={chartData}>
                        <CartesianGrid strokeDasharray="3 3" />

                        <XAxis dataKey="brand" />

                        <YAxis />

                        <Tooltip />

                        <Bar
                            dataKey="revenue"
                            fill="#38bdf8"
                        />
                    </BarChart>
                </ResponsiveContainer>
            </div>
        </div>
    );
}

export default TopBrandsChart;