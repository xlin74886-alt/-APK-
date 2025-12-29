import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset


class MLP(nn.Module):
    def __init__(self, input_size, hidden_size, output_size):
        super(MLP, self).__init__()
        self.fc1 = nn.Linear(input_size, hidden_size)
        self.relu = nn.ReLU()
        self.fc2 = nn.Linear(hidden_size, output_size)

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        x = self.fc2(x)
        return x


def train_mlp(mlp, data, labels, epochs=51, batch_size=128, learning_rate=0.001):
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(mlp.parameters(), lr=learning_rate)

    data_loader = DataLoader(TensorDataset(data, labels), batch_size=batch_size, shuffle=True)
    for epoch in range(epochs):
        for inputs, targets in data_loader:
            optimizer.zero_grad()
            outputs = mlp(inputs)
            loss = criterion(outputs, targets)
            loss.backward()
            optimizer.step()

        if epoch % 25 == 0:
            print(f'Epoch {epoch + 1}, Loss: {loss.item()}')


mlp = MLP(input_size=3606, hidden_size=128, output_size=2)


def load_mlp_model(model_path):
    mlp_loaded = MLP(input_size=3606, hidden_size=128, output_size=2)
    mlp_loaded.load_state_dict(torch.load(model_path))
    mlp_loaded.eval()
    return mlp_loaded
