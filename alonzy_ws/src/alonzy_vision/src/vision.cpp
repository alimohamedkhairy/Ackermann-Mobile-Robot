#include "../include/alonzy_vision/vision.hpp"

class ComputerVision : public rclcpp::Node
{

    public:

        ComputerVision() : Node("Computer_Vision")
        {

            RCLCPP_INFO(this->get_logger(), "Computer Vision Initiated");

            cameraRaw_ = this->create_subscription<sensor_msgs::msg::Image>("camera/raw_image", rclcpp::SensorDataQoS(), std::bind(&ComputerVision::image_callback, this, std::placeholders::_1));
            cameraInfo_ = this->create_subscription<sensor_msgs::msg::CameraInfo>("camera/camera_info", rclcpp::SensorDataQoS(), std::bind(&ComputerVision::info_callback, this, std::placeholders::_1));
            liderScan_ = this->create_subscription<sensor_msgs::msg::LaserScan>("/scan", rclcpp::SensorDataQoS(), std::bind(&ComputerVision::lidar_callback, this, std::placeholders::_1));

            lidarPublish_ = this->create_publisher<sensor_msgs::msg::LaserScan>("/scan/measured", rclcpp::SensorDataQoS());

        }

    private:

        void info_callback(const sensor_msgs::msg::CameraInfo::SharedPtr info)
        {
            
            if (init)
            {
                RCLCPP_INFO(this->get_logger(), "Camera Width: %d", info->width);
                RCLCPP_INFO(this->get_logger(), "Camera Height: %d", info->height);
                init = false;
            }
        }

        void image_callback(const sensor_msgs::msg::Image::SharedPtr image)
        {
            
            if (lidar_ready)
            {
                cv_bridge::CvImageConstPtr cv_ptr;

                cv_ptr = cv_bridge::toCvShare(image, sensor_msgs::image_encodings::BGR8);

                cv::Mat gray;
                cv::cvtColor(cv_ptr->image, gray, cv::COLOR_BGR2GRAY);

                std::vector<cv::Point> points;
                const std::string decoded = detector_.detectAndDecode(gray, points);
                if (!decoded.empty()) {
                    recieved_ = decoded;
                    RCLCPP_INFO_THROTTLE(this->get_logger(), *this->get_clock(), 2000, "QR: %s", recieved_.c_str());
                }

            }
        }

        void lidar_callback(const sensor_msgs::msg::LaserScan::SharedPtr scan)
        {

            const float degRange = 20.f;
            const float minDist = 0.1f;
            const float maxDist = 0.7f;

            sensor_msgs::msg::LaserScan m = *scan;
            std::fill(m.ranges.begin(), m.ranges.end(), std::numeric_limits<float>::infinity());
            if (!m.intensities.empty())
            {
                std::fill(m.intensities.begin(), m.intensities.end(), 0.0f);
            }

            for (size_t i = 0; i < scan->ranges.size(); i++)
            {
                
                float rawAngle = scan->angle_min + i * scan->angle_increment;
                float angle = std::atan2(std::sin(rawAngle), std::cos(rawAngle));

                if (std::abs(rad2deg(angle)) < degRange)
                {
                    
                    if (scan->ranges[i] <= scan->range_max && scan->ranges[i] >= scan->range_min)
                    {
                        m.ranges[i] = scan->ranges[i];
                        if (i < scan->intensities.size())
                        {
                            m.intensities[i] = scan->intensities[i];
                        }
                        float distance = scan->ranges[i] * std::cos(angle);

                        if (distance > minDist && distance < maxDist)
                        {

                            lidar_ready = true;
                            //RCLCPP_INFO(this->get_logger(), "YOU ARE INSIDE RANGE!");

                        }
                        else lidar_ready = false;

                    }

                }

            }

            lidarPublish_->publish(m);

        }

        rclcpp::Subscription<sensor_msgs::msg::CameraInfo>::SharedPtr cameraInfo_;
        rclcpp::Subscription<sensor_msgs::msg::Image>::SharedPtr cameraRaw_;
        rclcpp::Subscription<sensor_msgs::msg::LaserScan>::SharedPtr liderScan_;
        rclcpp::Publisher<sensor_msgs::msg::LaserScan>::SharedPtr lidarPublish_;

        cv::QRCodeDetector detector_;
        std::string recieved_;

};

int main(int argc, char* argv[])
{

    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<ComputerVision>());
    rclcpp::shutdown();
    
}       