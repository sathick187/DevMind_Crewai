from devmind.tasks.workflow import DevMindWorkflow


def main():
    print("=" * 60)
    print("                 DEVMIND")
    print("        AI SOFTWARE DEVELOPMENT TEAM")
    print("=" * 60)

    request = input("\nEnter your feature request:\n> ")

    if not request.strip():
        print("Feature request cannot be empty.")
        return

    workflow = DevMindWorkflow()
    workflow.run(request)


if __name__ == "__main__":
    main()