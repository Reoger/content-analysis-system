"""Review workflow for content approval."""
import sys
from typing import List, Dict, Any
from ..utils.logger import logger


class ContentReview:
    """Interactive CLI review for generated content."""

    def __init__(self, require_approval: bool = True):
        """
        Initialize content review.

        Args:
            require_approval: Whether to require user approval
        """
        self.require_approval = require_approval
        logger.info("Content review initialized")

    def review_content(
        self,
        generated_content: List[Dict[str, Any]],
        edit_enabled: bool = True
    ) -> List[Dict[str, Any]]:
        """
        Interactive review of generated content.

        Args:
            generated_content: List of generated articles
            edit_enabled: Allow editing during review

        Returns:
            List of approved articles
        """
        if not generated_content:
            logger.warning("No content to review")
            return []

        approved = []

        for i, item in enumerate(generated_content, 1):
            content = item.get('content', {})
            title = content.get('title', 'Untitled')
            article_content = content.get('content', '')
            tags = content.get('tags', [])
            rationale = content.get('rationale', {})

            print("\n" + "=" * 80)
            print(f"Article {i}/{len(generated_content)}")
            print("=" * 80)

            print(f"\n📝 Title: {title}")
            print(f"\n📄 Content:\n{article_content}")
            print(f"\n🏷️  Tags: {', '.join(tags)}")

            if rationale:
                print(f"\n💡 Rationale:")
                print(f"  - Pattern Kept: {rationale.get('pattern_kept', 'N/A')}")
                print(f"  - Substance Changed: {rationale.get('substance_changed', 'N/A')}")
                print(f"  - Expected Appeal: {rationale.get('expected_appeal', 'N/A')}")

            if self.require_approval:
                choice = self._get_approval_choice(i, len(generated_content), edit_enabled)

                if choice == 'y':
                    approved.append(item)
                    logger.info(f"Approved article {i}: {title}")
                elif choice == 'e' and edit_enabled:
                    edited = self._edit_content(item)
                    if edited:
                        approved.append(edited)
                        logger.info(f"Edited and approved article {i}")
                elif choice == 's':
                    logger.info(f"Skipped article {i}")
                    continue
                elif choice == 'q':
                    logger.info(f"Quit review after {i-1} articles")
                    break
            else:
                # Auto-approve all content
                approved.append(item)
                logger.info(f"Auto-approved article {i}: {title}")

        print(f"\n{'=' * 80}")
        print(f"Review complete: {len(approved)}/{len(generated_content)} articles approved")
        print(f"{'=' * 80}\n")

        return approved

    def _get_approval_choice(
        self,
        current: int,
        total: int,
        edit_enabled: bool
    ) -> str:
        """
        Get user approval choice.

        Args:
            current: Current article number
            total: Total number of articles
            edit_enabled: Whether edit option is available

        Returns:
            User's choice (y/e/s/q)
        """
        options = "Y) Approve"
        if edit_enabled:
            options += "/E) Edit"
        options += "/S) Skip/Q) Quit"

        while True:
            try:
                choice = input(f"\nApprove this article? ({options}): ").strip().lower()
                if choice in ['y', 'e', 's', 'q']:
                    if choice == 'e' and not edit_enabled:
                        print("Edit option not enabled")
                        continue
                    return choice
                print("Invalid choice. Please enter Y, E, S, or Q")
            except (EOFError, KeyboardInterrupt):
                print("\nReview interrupted")
                return 'q'

    def _edit_content(self, item: Dict[str, Any]) -> Dict[str, Any]:
        """
        Edit content interactively.

        Args:
            item: Content item to edit

        Returns:
            Edited item or None if cancelled
        """
        content = item.get('content', {})

        print("\n--- Edit Mode ---")
        print("What would you like to edit?")
        print("1) Title")
        print("2) Content")
        print("3) Tags")
        print("4) Cancel")

        while True:
            try:
                choice = input("\nSelect option (1-4): ").strip()

                if choice == '1':
                    new_title = input(f"New title [{content.get('title', '')}]: ").strip()
                    if new_title:
                        content['title'] = new_title
                        print(f"✓ Title updated")

                elif choice == '2':
                    print(f"\nCurrent content:\n{content.get('content', '')}")
                    new_content = input("\nNew content (press Enter to keep current): ").strip()
                    if new_content:
                        content['content'] = new_content
                        print(f"✓ Content updated")

                elif choice == '3':
                    current_tags = ', '.join(content.get('tags', []))
                    new_tags = input(f"New tags [{current_tags}]: ").strip()
                    if new_tags:
                        content['tags'] = [tag.strip() for tag in new_tags.split(',')]
                        print(f"✓ Tags updated")

                elif choice == '4':
                    return None

                # Show preview and confirm
                print("\n--- Preview ---")
                print(f"Title: {content.get('title', 'Untitled')}")
                print(f"Content: {content.get('content', '')[:200]}...")
                print(f"Tags: {', '.join(content.get('tags', []))}")

                confirm = input("\nSave changes? (Y/N): ").strip().lower()
                if confirm == 'y':
                    item['content'] = content
                    return item
                else:
                    return None

            except (EOFError, KeyboardInterrupt):
                print("\nEdit cancelled")
                return None

    def batch_review(
        self,
        generated_content: List[Dict[str, Any]],
        batch_size: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Review content in batches.

        Args:
            generated_content: List of generated articles
            batch_size: Number of articles per batch

        Returns:
            List of approved articles
        """
        approved = []

        for i in range(0, len(generated_content), batch_size):
            batch = generated_content[i:i + batch_size]
            print(f"\n{'=' * 80}")
            print(f"Batch {i // batch_size + 1}/{(len(generated_content) + batch_size - 1) // batch_size}")
            print(f"{'=' * 80}")

            batch_approved = self.review_content(batch, edit_enabled=False)
            approved.extend(batch_approved)

        return approved
