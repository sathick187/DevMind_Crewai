from crew import create_crew


def main():
    crew = create_crew()

    result = crew.kickoff()

    print("\n===== FINAL RESULT =====\n")
    print(result)


if __name__ == "__main__":
    main()