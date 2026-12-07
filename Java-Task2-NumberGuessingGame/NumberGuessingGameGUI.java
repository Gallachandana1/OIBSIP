/**
 * Number Guessing Game (Swing Graphical User Interface)
 * Track: Java Development | Task 2
 * Oasis Infobyte — SIP
 * Author: Galla Chandana
 */

import javax.swing.*;
import javax.swing.border.EmptyBorder;
import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import java.util.ArrayList;
import java.util.Random;

public class NumberGuessingGameGUI extends JFrame {
    private int targetNumber;
    private int maxRange;
    private int maxAttempts;
    private int attemptsLeft;
    private int currentRound = 1;
    private int totalScore = 0;
    private final ArrayList<String> roundHistory = new ArrayList<>();
    private final Random random = new Random();

    // UI Components
    private JComboBox<String> difficultyCombo;
    private JTextField guessField;
    private JButton guessButton;
    private JButton playAgainButton;
    private JLabel feedbackLabel;
    private JLabel attemptsLabel;
    private JLabel scoreLabel;
    private JTextArea historyArea;
    private JProgressBar attemptsBar;

    public NumberGuessingGameGUI() {
        setTitle("Number Guessing Master — Oasis Infobyte (Galla Chandana)");
        setSize(650, 680);
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);
        getContentPane().setBackground(new Color(11, 15, 25));
        setLayout(new BorderLayout(10, 10));

        initUI();
        startNewRound();
    }

    private void initUI() {
        // Header
        JPanel headerPanel = new JPanel();
        headerPanel.setBackground(new Color(17, 24, 39));
        headerPanel.setBorder(new EmptyBorder(15, 20, 15, 20));
        headerPanel.setLayout(new GridLayout(2, 1));

        JLabel titleLabel = new JLabel("Number Guessing Master", SwingConstants.CENTER);
        titleLabel.setFont(new Font("Segoe UI", Font.BOLD, 22));
        titleLabel.setForeground(new Color(56, 189, 248));
        headerPanel.add(titleLabel);

        JLabel subLabel = new JLabel("Oasis Infobyte SIP • Java Task 2 • Interactive Swing Engine", SwingConstants.CENTER);
        subLabel.setFont(new Font("Segoe UI", Font.PLAIN, 12));
        subLabel.setForeground(new Color(148, 163, 184));
        headerPanel.add(subLabel);

        add(headerPanel, BorderLayout.NORTH);

        // Center Panel (Controls & Guess Input)
        JPanel centerPanel = new JPanel();
        centerPanel.setBackground(new Color(11, 15, 25));
        centerPanel.setBorder(new EmptyBorder(15, 25, 15, 25));
        centerPanel.setLayout(new BoxLayout(centerPanel, BoxLayout.Y_AXIS));

        // Difficulty Selector
        JPanel diffPanel = new JPanel(new FlowLayout(FlowLayout.CENTER));
        diffPanel.setBackground(new Color(11, 15, 25));
        JLabel diffLabel = new JLabel("Select Difficulty Level: ");
        diffLabel.setForeground(new Color(203, 213, 225));
        diffLabel.setFont(new Font("Segoe UI", Font.BOLD, 13));

        String[] levels = {"Easy (1 – 50, 10 attempts)", "Medium (1 – 100, 7 attempts)", "Hard (1 – 200, 5 attempts)"};
        difficultyCombo = new JComboBox<>(levels);
        difficultyCombo.setSelectedIndex(1); // Default Medium
        difficultyCombo.setFont(new Font("Segoe UI", Font.PLAIN, 12));
        difficultyCombo.addActionListener(e -> startNewRound());

        diffPanel.add(diffLabel);
        diffPanel.add(difficultyCombo);
        centerPanel.add(diffPanel);

        centerPanel.add(Box.createRigidArea(new Dimension(0, 10)));

        // Status Row (Attempts & Score)
        JPanel statsPanel = new JPanel(new GridLayout(1, 2, 10, 0));
        statsPanel.setBackground(new Color(17, 24, 39));
        statsPanel.setBorder(new EmptyBorder(10, 15, 10, 15));

        attemptsLabel = new JLabel("Attempts Left: 7", SwingConstants.CENTER);
        attemptsLabel.setFont(new Font("Segoe UI", Font.BOLD, 14));
        attemptsLabel.setForeground(new Color(245, 158, 11));

        scoreLabel = new JLabel("Total Score: 0 pts", SwingConstants.CENTER);
        scoreLabel.setFont(new Font("Segoe UI", Font.BOLD, 14));
        scoreLabel.setForeground(new Color(16, 185, 129));

        statsPanel.add(attemptsLabel);
        statsPanel.add(scoreLabel);
        centerPanel.add(statsPanel);

        centerPanel.add(Box.createRigidArea(new Dimension(0, 12)));

        // Progress Bar
        attemptsBar = new JProgressBar();
        attemptsBar.setValue(100);
        attemptsBar.setForeground(new Color(56, 189, 248));
        attemptsBar.setBackground(new Color(30, 41, 59));
        attemptsBar.setBorderPainted(false);
        centerPanel.add(attemptsBar);

        centerPanel.add(Box.createRigidArea(new Dimension(0, 15)));

        // Input Form
        JPanel inputPanel = new JPanel(new FlowLayout(FlowLayout.CENTER, 10, 0));
        inputPanel.setBackground(new Color(11, 15, 25));

        JLabel promptLabel = new JLabel("Your Guess:");
        promptLabel.setForeground(new Color(248, 250, 252));
        promptLabel.setFont(new Font("Segoe UI", Font.BOLD, 14));

        guessField = new JTextField(8);
        guessField.setFont(new Font("Segoe UI", Font.BOLD, 16));
        guessField.setHorizontalAlignment(JTextField.CENTER);
        guessField.setBackground(new Color(30, 41, 59));
        guessField.setForeground(Color.WHITE);
        guessField.setCaretColor(new Color(56, 189, 248));

        guessButton = new JButton("Submit Guess");
        guessButton.setFont(new Font("Segoe UI", Font.BOLD, 13));
        guessButton.setBackground(new Color(2, 132, 199));
        guessButton.setForeground(Color.WHITE);
        guessButton.setFocusPainted(false);
        guessButton.setCursor(new Cursor(Cursor.HAND_CURSOR));

        inputPanel.add(promptLabel);
        inputPanel.add(guessField);
        inputPanel.add(guessButton);
        centerPanel.add(inputPanel);

        centerPanel.add(Box.createRigidArea(new Dimension(0, 15)));

        // Feedback Result Card
        feedbackLabel = new JLabel("Enter a guess to begin Round 1!", SwingConstants.CENTER);
        feedbackLabel.setAlignmentX(Component.CENTER_ALIGNMENT);
        feedbackLabel.setFont(new Font("Segoe UI", Font.BOLD, 16));
        feedbackLabel.setForeground(new Color(148, 163, 184));
        centerPanel.add(feedbackLabel);

        centerPanel.add(Box.createRigidArea(new Dimension(0, 15)));

        // Play Again Button
        playAgainButton = new JButton("🔄 Play Next Round");
        playAgainButton.setAlignmentX(Component.CENTER_ALIGNMENT);
        playAgainButton.setFont(new Font("Segoe UI", Font.BOLD, 13));
        playAgainButton.setBackground(new Color(99, 102, 241));
        playAgainButton.setForeground(Color.WHITE);
        playAgainButton.setFocusPainted(false);
        playAgainButton.setVisible(false);
        playAgainButton.setCursor(new Cursor(Cursor.HAND_CURSOR));
        centerPanel.add(playAgainButton);

        centerPanel.add(Box.createRigidArea(new Dimension(0, 15)));

        // Round History Log
        JLabel historyTitle = new JLabel("Session Match History:");
        historyTitle.setFont(new Font("Segoe UI", Font.BOLD, 12));
        historyTitle.setForeground(new Color(148, 163, 184));
        centerPanel.add(historyTitle);

        historyArea = new JTextArea(5, 20);
        historyArea.setEditable(false);
        historyArea.setBackground(new Color(17, 24, 39));
        historyArea.setForeground(new Color(203, 213, 225));
        historyArea.setFont(new Font("Consolas", Font.PLAIN, 12));
        JScrollPane scrollPane = new JScrollPane(historyArea);
        scrollPane.setBorder(BorderFactory.createLineBorder(new Color(30, 41, 59)));
        centerPanel.add(scrollPane);

        add(centerPanel, BorderLayout.CENTER);

        // Actions
        guessButton.addActionListener(e -> processGuess());
        guessField.addActionListener(e -> processGuess());
        playAgainButton.addActionListener(e -> {
            currentRound++;
            startNewRound();
        });
    }

    private void startNewRound() {
        int idx = difficultyCombo.getSelectedIndex();
        if (idx == 0) { // Easy
            maxRange = 50;
            maxAttempts = 10;
        } else if (idx == 2) { // Hard
            maxRange = 200;
            maxAttempts = 5;
        } else { // Medium
            maxRange = 100;
            maxAttempts = 7;
        }

        targetNumber = random.nextInt(maxRange) + 1;
        attemptsLeft = maxAttempts;

        attemptsLabel.setText("Attempts Left: " + attemptsLeft);
        feedbackLabel.setText("Round " + currentRound + ": Guess a number between 1 and " + maxRange);
        feedbackLabel.setForeground(new Color(148, 163, 184));
        attemptsBar.setValue(100);

        guessField.setText("");
        guessField.setEnabled(true);
        guessButton.setEnabled(true);
        playAgainButton.setVisible(false);
        difficultyCombo.setEnabled(false);
        guessField.requestFocus();
    }

    private void processGuess() {
        String input = guessField.getText().trim();
        if (input.isEmpty()) {
            feedbackLabel.setText("Please enter a numeric guess!");
            feedbackLabel.setForeground(new Color(239, 68, 68));
            return;
        }

        int guess;
        try {
            guess = Integer.parseInt(input);
        } catch (NumberFormatException e) {
            feedbackLabel.setText("Invalid entry! Numbers only.");
            feedbackLabel.setForeground(new Color(239, 68, 68));
            return;
        }

        if (guess < 1 || guess > maxRange) {
            feedbackLabel.setText("Out of range! Must be between 1 and " + maxRange);
            feedbackLabel.setForeground(new Color(245, 158, 11));
            return;
        }

        attemptsLeft--;
        int progress = (int) (((double) attemptsLeft / maxAttempts) * 100);
        attemptsBar.setValue(progress);
        attemptsLabel.setText("Attempts Left: " + attemptsLeft);

        if (guess == targetNumber) {
            // Victory
            int roundScore = (attemptsLeft + 1) * 20;
            totalScore += roundScore;
            scoreLabel.setText("Total Score: " + totalScore + " pts");

            feedbackLabel.setText("🎉 Correct! You found " + targetNumber + " in " + (maxAttempts - attemptsLeft) + " tries! (+" + roundScore + " pts)");
            feedbackLabel.setForeground(new Color(16, 185, 129));

            roundHistory.add("Round " + currentRound + " [WIN]: Guessed " + targetNumber + " in " + (maxAttempts - attemptsLeft) + " attempts (" + roundScore + " pts)");
            endRound();
        } else if (attemptsLeft <= 0) {
            // Defeat
            feedbackLabel.setText("❌ Game Over! The hidden number was " + targetNumber);
            feedbackLabel.setForeground(new Color(239, 68, 68));
            roundHistory.add("Round " + currentRound + " [LOST]: Target was " + targetNumber);
            endRound();
        } else {
            // Hints
            if (guess > targetNumber) {
                feedbackLabel.setText("📉 Too High! Try a smaller number.");
                feedbackLabel.setForeground(new Color(245, 158, 11));
            } else {
                feedbackLabel.setText("📈 Too Low! Try a larger number.");
                feedbackLabel.setForeground(new Color(56, 189, 248));
            }
            guessField.setText("");
            guessField.requestFocus();
        }
    }

    private void endRound() {
        guessField.setEnabled(false);
        guessButton.setEnabled(false);
        playAgainButton.setVisible(true);
        difficultyCombo.setEnabled(true);

        StringBuilder sb = new StringBuilder();
        for (String entry : roundHistory) {
            sb.append(entry).append("\n");
        }
        historyArea.setText(sb.toString());
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> {
            NumberGuessingGameGUI gui = new NumberGuessingGameGUI();
            gui.setVisible(true);
        });
    }
}

