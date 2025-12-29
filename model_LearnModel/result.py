import csv

from joblib import load
import pickle
import numpy as np
import pandas as pd
import torch
from sklearn.preprocessing import StandardScaler
import torch.nn.functional as F

from Preprocessing import get_test
from model import load_mlp_model


types = {0: "black", 1: "gamble", 2: "scam", 3: "sex", 4: "white"}


def get_data(path):

    # 源文件和目标文件路径
    source_file = "model/c.csv"
    target_file = path
    output_file = "model/e.csv"  # 输出文件，保持目标文件不变

    # 读取源文件内容
    source_data = []
    with open(source_file, 'r', newline='', encoding="UTF-8") as source_csv:
        reader = csv.reader(source_csv)
        for row in reader:
            source_data.append(row)

    # 读取目标文件内容
    target_data = []
    with open(target_file, 'r', newline='', encoding="UTF-8") as target_csv:
        reader = csv.reader(target_csv)
        for row in reader:
            target_data.append(row)

    # 将源文件数据插入到目标文件的第二行后面
    output_data = []
    output_data.extend(target_data[:1])  # 将目标文件的第一行保留
    output_data.extend(source_data)     # 插入源文件的数据
    output_data.extend(target_data[1:]) # 将目标文件的第二行之后的数据添加回去

    # 写入到输出文件
    with open(output_file, 'w', newline='') as output_csv:
        writer = csv.writer(output_csv)
        writer.writerows(output_data)

    print(f"已将 {source_file} 中的数据黏贴到 {target_file} 的第二行并保存到 {output_file} 中。")
    return output_file


def isScam(path):
    # 新数据集
    x_ = get_test(path)

    # 数据标准化
    scaler = StandardScaler()
    x_ = pd.DataFrame(scaler.fit_transform(x_))
    # 转换为张量
    x_ = torch.tensor(x_.values.astype('float32'))
    # 加载模型
    mlp_loaded = load_mlp_model('model/MLP_model.pth')

    # 使用训练好的多层感知器进行预测
    predictions = mlp_loaded(x_)
    probabilities = F.softmax(predictions, dim=1)
    _, predicted = torch.max(predictions, 1)

    # 获取最后一个预测结果的置信度
    last_prediction_confidence = probabilities[-1, predicted[-1]].item()

    return predicted[-1].item(), last_prediction_confidence


def isWhite(path):
    # 加载模型
    voting_clf_soft = load('model/model_isWhite.joblib')

    # 生成虚拟的新测试数据
    X_new = get_test(path)
    scaler = StandardScaler()
    X_new = scaler.fit_transform(X_new)
    # 获取每个类别的预测概率
    # 软投票模型在新数据集上的预测和准确率
    predictions_soft_new = voting_clf_soft.predict(X_new)
    ensemble_predictions = voting_clf_soft.predict_proba(X_new)

    # 计算置信度
    confidence_scores = np.max(ensemble_predictions, axis=1)

    return predictions_soft_new[-1], confidence_scores[-1]


def getType(path):
    # 加载新数据集
    x_new = get_test(path)
    x_new = x_new.values

    # 加载所有保存的模型
    with open('model/model_type.pkl', 'rb') as file:
        trained_models = pickle.load(file)

    # 初始化集成预测数组，其形状为 (样本数, 类别数)
    num_samples = x_new.shape[0]
    num_classes = len(trained_models[0].classes_)

    # 初始化集成预测数组
    ensemble_predictions = np.zeros((num_samples, num_classes))

    # 集成所有交叉验证模型进行概率预测
    for model in trained_models:
        # 获取每个模型的概率预测并累加`
        probabilities = model.predict_proba(x_new)
        ensemble_predictions += probabilities

    # 将累加的概率平均，以得到最终的集成预测
    ensemble_predictions /= len(trained_models)

    # 计算新数据集上的预测
    final_predictions = np.argmax(ensemble_predictions, axis=1)
    # 计算置信度
    confidence_scores_percentage = ensemble_predictions[np.arange(num_samples), final_predictions] * 100

    return final_predictions[-1], confidence_scores_percentage[-1]


def getResult(path):

    prediction, confidence = isScam(path)

    if prediction != 1:
        prediction, confidence = isWhite(path)
        if prediction == 0:
            prediction, confidence = getType(path)
        else:
            prediction += 3
    else:
        prediction = 2

    return types[prediction], confidence


if __name__ == "__main__":
    # get_data("E:/b.csv")
    prediction_, confidence_ = getResult(get_data(r"D:\rjb\output\results\8a9944ac301caba20aca0ca0451c044b\features\apk_feature.csv"))
    print(f"预测类别: {prediction_}, "f"置信度百分比: {confidence_}%")
