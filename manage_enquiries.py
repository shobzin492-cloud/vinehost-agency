import argparse
from database import get_enquiries, delete_enquiry, purge_expired_enquiries


def main():
    parser = argparse.ArgumentParser(description="VineHostAgency Enquiry Manager")
    parser.add_argument("action", choices=["list", "delete", "purge"])
    parser.add_argument("--id", help="Enquiry reference to delete")
    args = parser.parse_args()

    if args.action == "list":
        enquiries = get_enquiries()
        if not enquiries:
            print("No enquiries found.")
        for item in enquiries:
            print("\n" + "=" * 50)
            print("REFERENCE:", item["id"])
            print("DATE:", item["created_at"])
            for key, value in item["data"].items():
                print(f"{key.upper()}: {value}")
    elif args.action == "delete":
        if not args.id:
            parser.error("--id is required")
        print("Enquiry deleted." if delete_enquiry(args.id) else "Enquiry not found.")
    elif args.action == "purge":
        print(f"Deleted {purge_expired_enquiries()} expired enquiries.")


if __name__ == "__main__":
    main()
