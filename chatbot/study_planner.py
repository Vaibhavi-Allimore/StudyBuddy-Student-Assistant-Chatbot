def create_study_plan(subjects, hours):
    """Create a simple daily study timetable."""

    if not subjects:
        return "Please enter at least one subject! 😊"

    if hours <= 0:
        return "Please enter a valid number of study hours!"

    time_per_subject = hours / len(subjects)

    plan = "📚 Your Daily Study Plan\n\n"

    for index, subject in enumerate(subjects, start=1):
        plan += (
            f"{index}. {subject.strip()} "
            f"- {time_per_subject:.1f} hours\n"
        )

    plan += "\n🎯 Stay focused and take short breaks!"

    return plan