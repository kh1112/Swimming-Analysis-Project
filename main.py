"""Example workflow for the swimming analytics tool."""

from src import api_clients, analysis, db


def load_sample_data() -> list[dict]:
    # This sample data shows the form expected from a real API.
    return [
        {
            "swimmer_id": "12345",
            "event": "100 Freestyle",
            "distance": 100,
            "stroke": "Freestyle",
            "time_seconds": 56.12,
            "date": "2025-09-01",
            "meet_name": "Local Invite",
            "source": "sample",
        },
        {
            "swimmer_id": "12345",
            "event": "100 Freestyle",
            "distance": 100,
            "stroke": "Freestyle",
            "time_seconds": 55.80,
            "date": "2025-10-01",
            "meet_name": "City Champs",
            "source": "sample",
        },
        {
            "swimmer_id": "12345",
            "event": "100 Freestyle",
            "distance": 100,
            "stroke": "Freestyle",
            "time_seconds": 55.20,
            "date": "2025-11-01",
            "meet_name": "Regionals",
            "source": "sample",
        },
    ]


def main() -> None:
    conn = db.get_connection()
    db.create_schema(conn)

    swimmer = {
        "swimmer_id": "12345",
        "first_name": "Aiden",
        "last_name": "Swimmer",
        "team": "Blue Dolphins",
    }
    db.insert_swimmer(conn, swimmer)

    sample_results = load_sample_data()
    db.insert_performances(conn, sample_results)

    performances = db.fetch_performances(conn, swimmer_id="12345", event="100 Freestyle")
    records = [dict(row) for row in performances]

    df = analysis.build_performance_dataframe(records)
    summary = analysis.summarize_trend(df)
    prediction = analysis.predict_improvement(df)
    personal_best = db.get_personal_best(conn, swimmer_id="12345", event="100 Freestyle")

    print("Swimmer summary:")
    print(summary)
    print("\nPrediction:")
    print(prediction)

    for row in records:
        if personal_best is not None:
            rating = analysis.rate_swim(row["time_seconds"], personal_best)
            print(f"{row['date']}: {row['event']} = {row['time_seconds']}s -> {rating}")

    # Example: how to call API functions (replace with real API values when available)
    # swimcloud_api_key = "YOUR_SWIMCLOUD_KEY"
    # usaswim_api_key = "YOUR_USASWIMMING_KEY"
    # data1 = api_clients.fetch_swimcloud_results(swimcloud_api_key, swimmer_id="12345")
    # data2 = api_clients.fetch_usaswimming_results(usaswim_api_key, swimmer_id="12345")


if __name__ == "__main__":
    main()
