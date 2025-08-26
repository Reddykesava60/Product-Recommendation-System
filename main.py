import numpy as np

class RecommendationSystem:
    def __init__(self, num_users, num_products):
        # Initialize frequency matrix (users x products)
        self.freq_matrix = np.zeros((num_users, num_products), dtype=int)
        self.num_users = num_users
        self.num_products = num_products

    def view_product(self, user_id, product_id):
        """Record when a user interacts with a product."""
        self.freq_matrix[user_id, product_id] += 1

    def recommend_products(self, user_id, top_n=5):
        """Generate ranked recommendations for a user."""
        # Get user's interaction history
        user_history = self.freq_matrix[user_id]

        # Exclude already viewed products
        scores = np.where(user_history == 0, self.freq_matrix.sum(axis=0), -1)

        # Rank products by popularity (excluding seen ones)
        ranked_products = np.argsort(scores)[::-1]

        return ranked_products[:top_n]

    def show_user_history(self, user_id):
        """Show all products a user has interacted with."""
        return np.nonzero(self.freq_matrix[user_id])[0]


# Example Usage
if __name__ == "__main__":
    system = RecommendationSystem(num_users=3, num_products=6)

    # Simulate product views
    system.view_product(0, 1)
    system.view_product(0, 2)
    system.view_product(1, 2)
    system.view_product(1, 3)
    system.view_product(2, 1)
    system.view_product(2, 4)

    print("User 0 history:", system.show_user_history(0))
    print("Recommendations for User 0:", system.recommend_products(0, top_n=3))
