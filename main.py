import numpy as np

class RecommendationSystem:
    def __init__(self, num_users, num_products):
        self.freq_matrix = np.zeros((num_users, num_products), dtype=int)
        self.num_users = num_users
        self.num_products = num_products

    def view_product(self, user_id, product_id):
        """Record when a user interacts with a product."""
        self.freq_matrix[user_id, product_id] += 1

    def recommend_products(self, user_id, top_n=5):
        """Generate ranked recommendations for a user."""
        user_history = self.freq_matrix[user_id]
        scores = np.where(user_history == 0, self.freq_matrix.sum(axis=0), -1)
        ranked_products = np.argsort(scores)[::-1]
        return ranked_products[:top_n]

    def show_user_history(self, user_id):
        """Show all products a user has interacted with."""
        return np.nonzero(self.freq_matrix[user_id])[0]


def main():
    system = RecommendationSystem(num_users=3, num_products=6)

    while True:
        print("\n--- Recommendation System ---")
        print("1. View a product")
        print("2. Show user history")
        print("3. Get recommendations")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            user = int(input("Enter user ID (0–2): "))
            product = int(input("Enter product ID (0–5): "))
            system.view_product(user, product)
            print(f"✅ User {user} viewed product {product}")

        elif choice == "2":
            user = int(input("Enter user ID (0–2): "))
            history = system.show_user_history(user)
            print(f"📜 User {user} history: {list(history)}")

        elif choice == "3":
            user = int(input("Enter user ID (0–2): "))
            recs = system.recommend_products(user, top_n=3)
            print(f"⭐ Recommendations for User {user}: {list(recs)}")

        elif choice == "4":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
