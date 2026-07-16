from replay.replay_runner import ReplayRunner


def main():

    runner = ReplayRunner()

    runner.run(

        instrument="NSE_INDEX|Nifty 50",

        from_date="2026-06-01",

        to_date="2026-06-30"

    )


if __name__ == "__main__":

    main()